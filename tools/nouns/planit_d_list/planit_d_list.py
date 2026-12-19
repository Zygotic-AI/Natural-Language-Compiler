"""Gate Planit produce D-list (ADR 0108)."""

from __future__ import annotations

# nlc:decision-point=interview-working-set-gcarr-goals

BOUNDARY = "bba-emit"

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_ROOT_NAMES = {
    "invoice-correct",
    "changed-only-ok",
    "retrying-nested-ok",
}


def skip_specimen(root: Path) -> bool:
    return root.name in SKIP_ROOT_NAMES


def load_d_list(path: Path) -> tuple[object | None, str | None]:
    if not path.is_file():
        return None, f"missing {path.as_posix()}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, f"invalid json {path.as_posix()}: {exc}"
    return data, None


def d_list_errors(data: object, *, rel: str) -> list[str]:
    if not isinstance(data, list):
        return [f"{rel}: D-list must be a JSON array"]
    errors: list[str] = []
    for i, item in enumerate(data):
        if not isinstance(item, str) or not item.strip():
            errors.append(f"{rel}[{i}]: each entry must be a non-empty string")
            continue
        if item != "none" and len(item) < 8:
            errors.append(f"{rel}[{i}]: guid must be at least 8 characters (or 'none')")
    return errors


def pipeline_produce_dirs(root: Path) -> list[Path]:
    pipeline = root / ".nlc" / "pipeline"
    if not pipeline.is_dir():
        return []
    found: list[Path] = []
    for path in sorted(pipeline.rglob("emit-manifest.json")):
        if path.is_file():
            found.append(path.parent)
    return found


def collect_errors(root: Path) -> list[str]:
    errors: list[str] = []
    schema = ROOT / "integrity" / "schemas" / "planit-d-list.schema.json"
    if root == ROOT and not schema.is_file():
        errors.append("missing integrity/schemas/planit-d-list.schema.json")
    for folder in pipeline_produce_dirs(root):
        rel = (folder / "d-list.json").relative_to(root).as_posix()
        data, missing = load_d_list(folder / "d-list.json")
        if missing:
            errors.append(missing.replace(str(folder / "d-list.json"), rel))
            continue
        errors.extend(d_list_errors(data, rel=rel))
        manifest = folder / "emit-manifest.json"
        if manifest.is_file():
            try:
                payload = json.loads(manifest.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"{manifest.relative_to(root).as_posix()}: invalid json {exc}")
            else:
                if "d_list" not in payload:
                    errors.append(f"{manifest.relative_to(root).as_posix()}: missing d_list")
                elif not isinstance(payload.get("d_list"), list):
                    errors.append(f"{manifest.relative_to(root).as_posix()}: d_list must be an array")
    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]).resolve() if args else ROOT
    if skip_specimen(root):
        print("RESULT:MET skip (invoice-correct specimen)")
        return 0
    errors = collect_errors(root)
    if errors:
        for item in errors:
            print(f"VIOLATION {item}")
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
