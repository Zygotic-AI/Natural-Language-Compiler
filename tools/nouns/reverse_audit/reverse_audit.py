"""X2: reverse-audit runner (NLC-0024-05, NLC-0050-01)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BOUNDARY = "bba-emit"

# nlc:rule=NLC-0050-01

_TOOLS = Path(__file__).resolve().parents[2]
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from nouns.evidence_ref.evidence_ref import commit_pins_in_text  # noqa: E402
from nouns.fitness_no_history_ids_in_evidence.fitness_no_history_ids_in_evidence import (  # noqa: E402
    ROOT as EVIDENCE_ROOT,
    should_scan,
)

ADR_0050 = "0050"
PATH_TOKEN = re.compile(
    r"\b((?:examples|integrity)/[^\s`'\"|]+|FINDINGS\.md|tools/nouns/assert_[^\s`'\"|]+)"
)
UNBOUND_0050 = "derived applicable ADR '0050' is unbound"
COMMIT_AS_IDENTITY = "scan-root produce uses git commit as identity"


def resolve_input(path: Path) -> Path | None:
    if path.is_file():
        return path
    if path.is_dir():
        candidate = path / "audit.json"
        if candidate.is_file():
            return candidate
    return None


def _as_rel(path_str: str) -> str:
    return path_str.strip().replace("\\", "/").lstrip("./")


def _paths_from_value(value: object) -> list[str]:
    out: list[str] = []
    if isinstance(value, str) and value.strip():
        out.append(_as_rel(value))
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, str) and item.strip():
                out.append(_as_rel(item))
    return out


def _paths_from_text(text: str) -> list[str]:
    found: list[str] = []
    for match in PATH_TOKEN.finditer(text):
        found.append(_as_rel(match.group(1).rstrip(".,;:)[]")))
    return found


def iter_statement_rows(plan: dict) -> list[tuple[list[str], str]]:
    rows: list[tuple[list[str], str]] = []
    for step in plan.get("steps") or []:
        if not isinstance(step, dict):
            continue
        desc = str(step.get("description") or "")
        paths = _paths_from_value(step.get("produce_paths"))
        paths.extend(_paths_from_text(desc))
        rows.append((paths, desc))
    for action in plan.get("actions") or []:
        if not isinstance(action, dict):
            continue
        desc = str(action.get("description") or "")
        paths = _paths_from_value(action.get("produce_paths"))
        paths.extend(_paths_from_value(action.get("paths")))
        paths.extend(_paths_from_value(action.get("artifact_path")))
        paths.extend(_paths_from_value(action.get("path")))
        paths.extend(_paths_from_text(desc))
        rows.append((paths, desc))
    return rows


def scan_root_produce(plan: dict, root: Path) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for paths, desc in iter_statement_rows(plan):
        for rel in paths:
            try:
                if not should_scan(root / rel):
                    continue
            except ValueError:
                continue
            key = (rel, desc)
            if key in seen:
                continue
            seen.add(key)
            found.append((rel, desc))
    return found


def validate(data: dict, plan: dict | None = None, root: Path | None = None) -> list[str]:
    v: list[str] = []
    adrs = data.get("applicable_adrs")
    bindings = data.get("bindings")
    if not isinstance(adrs, list):
        return ["applicable_adrs must be a list"]
    if not isinstance(bindings, list):
        return ["bindings must be a list"]
    bound = {b.get("adr_id") for b in bindings if isinstance(b, dict)}
    for adr in adrs:
        if adr not in bound:
            v.append(f"applicable ADR {adr!r} is unbound to any action")
    if plan is not None:
        repo = root or EVIDENCE_ROOT
        adrs_norm = {str(item) for item in adrs}
        bound_norm = {str(item) for item in bound if item is not None}
        saw_unbound = False
        saw_commit = False
        for _rel, desc in scan_root_produce(plan, repo):
            if ADR_0050 not in adrs_norm or ADR_0050 not in bound_norm:
                if not saw_unbound:
                    v.append(UNBOUND_0050)
                    saw_unbound = True
            pins = commit_pins_in_text(repo, desc)
            if pins and not saw_commit:
                v.append(COMMIT_AS_IDENTITY)
                saw_commit = True
    return v


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    parser = argparse.ArgumentParser(description="X2 reverse audit")
    parser.add_argument("audit", nargs="?", default=None)
    parser.add_argument("--plan", type=Path, default=None)
    ns = parser.parse_args(args)
    if ns.plan is not None and ns.audit is None:
        print("VIOLATION --plan requires an audit file")
        print("RESULT:NOT_MET")
        return 1
    path = Path(ns.audit).resolve() if ns.audit is not None else None
    target = resolve_input(path) if path is not None else None
    if target is None:
        print("RESULT:MET")
        print("note: no audit file given; gate is default-closed and passes empty")
        return 0
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"VIOLATION invalid json: {exc}")
        print("RESULT:NOT_MET")
        return 1
    plan: dict | None = None
    if ns.plan is not None:
        plan_path = ns.plan.resolve()
        if not plan_path.is_file():
            print(f"VIOLATION missing plan file: {plan_path}")
            print("RESULT:NOT_MET")
            return 1
        try:
            loaded = json.loads(plan_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"VIOLATION invalid plan json: {exc}")
            print("RESULT:NOT_MET")
            return 1
        if not isinstance(loaded, dict):
            print("VIOLATION plan must be a JSON object")
            print("RESULT:NOT_MET")
            return 1
        plan = loaded
    violations = validate(data, plan=plan, root=EVIDENCE_ROOT)
    for row in violations:
        print(f"VIOLATION {row}")
    if violations:
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0
