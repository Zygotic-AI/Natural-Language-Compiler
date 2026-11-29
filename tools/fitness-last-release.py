#!/usr/bin/env python3
"""ADR 0066: last-release comparison base."""

# nlc:decision-point=last-release-comparison-base
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.release_tags.release_tags import last_release_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    if not (root / "adrs").is_dir():
        print("RESULT:MET")
        return 0
    errors = last_release_errors(root)
    for item in errors:
        print(f"VIOLATION {item}")
    if errors:
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
