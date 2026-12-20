#!/usr/bin/env python3
"""Landmine: /release that skips confirm is NOT_MET; live skill with confirm is MET."""
from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.release_front_door.release_front_door import collect_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    missing = collect_errors(ROOT / "examples" / "release-front-door-skip-confirm")
    live = collect_errors(ROOT)
    if not missing:
        print("ASSERT:FAIL skip-confirm skill did not NOT_MET")
        return 1
    if live:
        print("ASSERT:FAIL live /release did not MET")
        print(live)
        return 1
    print("ASSERT:PASS skip-confirm NOT_MET; live confirm-before-tag MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
