"""Refuse git-branch nicknames in a checked tree (ADR 0109)."""

from __future__ import annotations

# nlc:decision-point=field-common-vernacular

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

FORBIDDEN = (
    "release line",
    "release-line",
    "on the line",
)


def collect_errors(root: Path) -> list[str]:
    errors: list[str] = []
    if not root.is_dir():
        return [f"missing tree {root}"]
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        rel = path.relative_to(root).as_posix()
        for phrase in FORBIDDEN:
            if phrase in text:
                errors.append(f"{rel}: forbidden git nickname {phrase!r}; use branch")
    return errors


def main() -> int:
    root = Path(".").resolve()
    argv = sys.argv[1:]
    if argv:
        root = Path(argv[0]).resolve()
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
