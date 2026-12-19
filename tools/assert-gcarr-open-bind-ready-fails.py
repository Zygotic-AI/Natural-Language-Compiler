#!/usr/bin/env python3
"""Landmine: open GCARR + bind_ready is NOT_MET."""
from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.gcarr_board.gcarr_board import collect_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    errors = collect_errors(ROOT / "examples" / "gcarr-board-open-bind-ready")
    if not errors:
        print("ASSERT:FAIL open GCARR + bind_ready did not NOT_MET")
        return 1
    print("ASSERT:PASS open GCARR refuses bind_ready")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
