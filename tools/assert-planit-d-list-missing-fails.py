#!/usr/bin/env python3
"""Landmine: missing D-list is NOT_MET; empty array is MET."""
from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.planit_d_list.planit_d_list import collect_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    missing = collect_errors(ROOT / "examples" / "planit-d-list-missing")
    empty = collect_errors(ROOT / "examples" / "planit-d-list-empty")
    if not missing:
        print("ASSERT:FAIL missing D-list did not NOT_MET")
        return 1
    if empty:
        print("ASSERT:FAIL empty D-list did not MET")
        print(empty)
        return 1
    print("ASSERT:PASS missing D-list NOT_MET; empty array MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
