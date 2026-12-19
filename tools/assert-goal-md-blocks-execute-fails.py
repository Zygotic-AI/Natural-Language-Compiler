#!/usr/bin/env python3
"""Landmine: blocks-execute default on refuses unproven depends-on."""
from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.goal_md.goal_md import collect_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    errors = collect_errors(ROOT / "examples" / "goal-md-blocks-execute-on")
    if not errors:
        print("ASSERT:FAIL blocks-execute default on did not NOT_MET")
        return 1
    print("ASSERT:PASS blocks-execute default on refuses Planit execute")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
