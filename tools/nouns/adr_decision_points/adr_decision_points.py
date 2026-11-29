"""ADR 0063: one in-force owner per decision; Implements scan; catalog from headers."""

from __future__ import annotations

# nlc:decision-point=adr-decision-point-register

BOUNDARY = "bba-emit"

import json
import re
import sys
from pathlib import Path

from nouns.document_header.document_header import header_fields

ROOT = Path(__file__).resolve().parents[3]
REGISTER = "integrity/adr-decision-points.json"
_TOKEN = re.compile(
    r"(?:#\s*nlc:decision-point=|Implements:\s*)([a-z0-9][a-z0-9-]*)",
    re.I,
)
_SKIP_PARTS = {
    "__pycache__",
    ".venv",
    "node_modules",
    "fixtures",
    "history",
}
SCAN_ROOTS = (
    "tools",
    ".agents/skills",
    ".github",
)
WORKFLOW_ENFORCE = re.compile(
    r"nlc gate|ci_fitness|python3\s+tools/|\./nlc\s|./release",
    re.I,
)


def current_points(root: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in sorted((root / "adrs").glob("[0-9][0-9][0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        fields = header_fields(text)
        name = fields.get("Decision-point", "").strip()
        rows.append(
            {
                "adr": path.name[:4],
                "decision_point": name,
                "path": path.relative_to(root).as_posix(),
            }
        )
    return rows


def overlap_errors(rows: list[dict[str, str]]) -> list[str]:
    seen: dict[str, str] = {}
    errors: list[str] = []
    for row in rows:
        name = row["decision_point"]
        if not name:
            errors.append(f"{row['path']}: missing Decision-point")
            continue
        other = seen.get(name)
        if other:
            errors.append(f"decision-point {name!r} claimed by {other} and {row['adr']}")
        else:
            seen[name] = row["adr"]
    return errors


def _iter_scan_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for rel in SCAN_ROOTS:
        base = root / rel
        if not base.exists():
            continue
        if base.is_file():
            files.append(base)
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            if any(part in _SKIP_PARTS for part in path.parts):
                continue
            if path.suffix.lower() in {".pyc", ".png", ".jpg", ".gz", ".asc"}:
                continue
            files.append(path)
    return files


def implements_errors(root: Path, rows: list[dict[str, str]]) -> list[str]:
    catalog = {
        row["decision_point"]: row["adr"]
        for row in rows
        if row.get("decision_point")
    }
    errors: list[str] = []
    for path in _iter_scan_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rel = path.relative_to(root).as_posix()
        names = [m.group(1) for m in _TOKEN.finditer(text)]
        for name in names:
            if name not in catalog:
                errors.append(f"{rel}: Implements {name!r} is not a catalog decision-point")
        if rel.startswith(".github/workflows/") and rel.endswith((".yml", ".yaml")):
            if not names:
                errors.append(
                    f"{rel}: workflow that enforces a decision must carry Implements"
                )
        if rel.endswith("root-cause-analysis-standard.md"):
            if "rca-depth" not in names:
                errors.append(f"{rel}: RCA procedure must Implements rca-depth")
            if "does not stop at this repository" in text:
                errors.append(f"{rel}: RCA depth is ADR 0025; this file must point, not restate")
    return errors


def write_register(root: Path, rows: list[dict[str, str]]) -> None:
    payload = {"schema": 1, "adr": "0063", "points": rows}
    (root / REGISTER).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def register_drift_errors(root: Path, rows: list[dict[str, str]]) -> list[str]:
    register = root / REGISTER
    if not register.is_file():
        return [f"missing {REGISTER}"]
    payload = json.loads(register.read_text(encoding="utf-8"))
    listed = payload.get("points") if isinstance(payload, dict) else None
    if listed != rows:
        return [f"{REGISTER} drift; run with --write"]
    return []


def collect_errors(root: Path) -> list[str]:
    rows = current_points(root)
    return overlap_errors(rows) + implements_errors(root, rows)


def main() -> int:
    write = "--write" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--write"]
    root = Path(args[0]).resolve() if args else ROOT
    rows = current_points(root)
    if write:
        write_register(root, rows)
    errors = overlap_errors(rows) + implements_errors(root, rows)
    if not write:
        errors.extend(register_drift_errors(root, rows))
    for item in errors:
        print(f"VIOLATION {item}")
    if errors:
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
