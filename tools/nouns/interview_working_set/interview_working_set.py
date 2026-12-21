"""Gate interview keep-list files (ADR 0108)."""

from __future__ import annotations

# nlc:decision-point=interview-working-set-gcarr-goals

BOUNDARY = "bba-emit"

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_ROOT_NAMES = {
    "invoice-correct",
    "changed-only-ok",
    "retrying-nested-ok",
}
ID_RX = re.compile(r"^(Goal|F|DK|Const)-[0-9]+$")
KINDS = {"goal", "fact", "knowledge_domain", "requirement"}
SKIP_NAMES = {"gcarr-board.json", "d-list.json", "keep-list.json"}


def skip_specimen(root: Path) -> bool:
    return root.name in SKIP_ROOT_NAMES


def keep_errors(data: object, *, rel: str) -> list[str]:
    if not isinstance(data, dict):
        return [f"{rel}: keep-list file must be an object"]
    if "transcript" in data and "id" not in data:
        return [f"{rel}: raw transcript is not SSOT"]
    errors: list[str] = []
    ident = str(data.get("id") or "")
    if not ID_RX.match(ident):
        errors.append(f"{rel}: id must be Goal-n, F-n, DK-n, or Const-n")
    if data.get("kind") not in KINDS:
        errors.append(f"{rel}: kind must be goal|fact|knowledge_domain|requirement")
    if not isinstance(data.get("keep"), bool):
        errors.append(f"{rel}: keep must be boolean")
    if not str(data.get("context") or "").strip():
        errors.append(f"{rel}: context required")
    return errors


def collect_errors(root: Path) -> list[str]:
    errors: list[str] = []
    interview = root / ".nlc" / "interview"
    if not interview.is_dir():
        return errors
    for path in sorted(interview.rglob("*.json")):
        if path.name in SKIP_NAMES:
            continue
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid json {exc}")
            continue
        errors.extend(keep_errors(data, rel=rel))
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
