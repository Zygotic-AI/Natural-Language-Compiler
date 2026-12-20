"""Landmine: a second rglob/ls-files tree hasher that does not call the identity is refuse (ADR 0110)."""

from __future__ import annotations

BOUNDARY = "bba-emit"

# nlc:rule=NLC-0110-01

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
IDENTITY_REL = "tools/nouns/occupancy_identity/occupancy_identity.py"
KNOWN_BAD = ROOT / "tools/fixtures/second-tree-hash/parallel_walk.py"
_SKIP_PREFIXES = (
    "tools/fixtures/",
    "tools/nouns/assert_second_tree_hash_fails/",
)


def _call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return ""


def _is_star_rglob(node: ast.AST) -> bool:
    if not isinstance(node, ast.Call):
        return False
    if not isinstance(node.func, ast.Attribute) or node.func.attr != "rglob":
        return False
    if not node.args:
        return False
    arg0 = node.args[0]
    return isinstance(arg0, ast.Constant) and arg0.value == "*"


def _is_ls_files_call(node: ast.AST) -> bool:
    if not isinstance(node, ast.Call):
        return False
    blobs: list[object] = []
    for arg in node.args:
        if isinstance(arg, ast.Constant):
            blobs.append(arg.value)
        elif isinstance(arg, (ast.List, ast.Tuple)):
            blobs.extend(e.value for e in arg.elts if isinstance(e, ast.Constant))
    for kw in node.keywords:
        if isinstance(kw.value, ast.Constant):
            blobs.append(kw.value)
        elif isinstance(kw.value, (ast.List, ast.Tuple)):
            blobs.extend(e.value for e in kw.value.elts if isinstance(e, ast.Constant))
    return "ls-files" in blobs


def _expr_has_attr(node: ast.AST, attr: str) -> bool:
    for child in ast.walk(node):
        if isinstance(child, ast.Attribute) and child.attr == attr:
            return True
        if (
            isinstance(child, ast.Call)
            and isinstance(child.func, ast.Attribute)
            and child.func.attr == attr
        ):
            return True
    return False


def _function_calls_identity(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    for node in ast.walk(fn):
        if isinstance(node, ast.Call) and _call_name(node) == "occupancy_stable_file_walk_hash":
            return True
    return False


def _function_is_combined_tree_hasher(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """True when this function hashes many files from rglob('*') or git ls-files into one digest."""
    has_sha256 = False
    has_walk = False
    digest_names: set[str] = set()
    path_updates: set[str] = set()
    bytes_updates: set[str] = set()
    for node in ast.walk(fn):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            if _call_name(node.value) == "sha256":
                has_sha256 = True
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        digest_names.add(target.id)
        if _is_star_rglob(node) or _is_ls_files_call(node):
            has_walk = True
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "update"
            and isinstance(node.func.value, ast.Name)
            and node.args
        ):
            target = node.func.value.id
            arg = node.args[0]
            if _expr_has_attr(arg, "read_bytes"):
                bytes_updates.add(target)
            if _expr_has_attr(arg, "encode") or _expr_has_attr(arg, "as_posix"):
                path_updates.add(target)
    combined = bool((digest_names | path_updates | bytes_updates) and (path_updates & bytes_updates))
    return has_sha256 and has_walk and combined


def _iter_functions(tree: ast.AST) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
    found: list[ast.FunctionDef | ast.AsyncFunctionDef] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found.append(node)
    return found


def _is_tree_walk_hasher(source: str) -> bool:
    """True when source hashes many files from rglob('*') or git ls-files into one digest."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False
    return any(_function_is_combined_tree_hasher(fn) for fn in _iter_functions(tree))


def _calls_identity(source: str) -> bool:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return False
    return any(_function_calls_identity(fn) for fn in _iter_functions(tree))


def _unbound_tree_hashers(source: str) -> list[str]:
    """Function names that walk+hash the tree and do not call the identity."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    names: list[str] = []
    for fn in _iter_functions(tree):
        if _function_is_combined_tree_hasher(fn) and not _function_calls_identity(fn):
            names.append(fn.name)
    return names


def second_tree_hash_errors(root: Path) -> list[str]:
    """NOT_MET when a tools file walks the whole tree without calling the identity."""
    errors: list[str] = []
    tools = root / "tools"
    if not tools.is_dir():
        return ["missing tools/"]
    identity_path = root / IDENTITY_REL
    if not identity_path.is_file():
        errors.append(f"missing {IDENTITY_REL}")
        return errors
    identity_src = identity_path.read_text(encoding="utf-8")
    if not _is_tree_walk_hasher(identity_src):
        errors.append(f"{IDENTITY_REL} is not the occupancy-stable file-walk")
    for path in tools.rglob("*.py"):
        rel = path.relative_to(root).as_posix()
        if rel == IDENTITY_REL:
            continue
        if any(rel.startswith(prefix) for prefix in _SKIP_PREFIXES):
            continue
        source = path.read_text(encoding="utf-8")
        try:
            ast.parse(source)
        except SyntaxError as exc:
            errors.append(f"{rel}: syntax error {exc}")
            continue
        unbound = _unbound_tree_hashers(source)
        if unbound:
            errors.append(
                f"{rel}: second tree file-walk hasher {unbound!r} (ADR 0110)"
            )
    return errors


def main() -> int:
    if not KNOWN_BAD.is_file():
        print("ASSERT:FAIL missing known-bad parallel_walk.py")
        return 1
    bad_src = KNOWN_BAD.read_text(encoding="utf-8")
    if not _is_tree_walk_hasher(bad_src) or _calls_identity(bad_src):
        print("ASSERT:FAIL known-bad specimen is not a parallel tree walk")
        return 1
    errors = second_tree_hash_errors(ROOT)
    if errors:
        for item in errors:
            print(f"ASSERT:FAIL {item}")
        return 1
    print("ASSERT:PASS no second independent tree file-walk hasher")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
