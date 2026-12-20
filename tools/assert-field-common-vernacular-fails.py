#!/usr/bin/env python3
"""Landmine: calling a git branch a line is NOT_MET (ADR 0109)."""
from __future__ import annotations

# nlc:decision-point=field-common-vernacular

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.field_common_vernacular.field_common_vernacular import (  # noqa: E402
    collect_errors,
)

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    bad = collect_errors(ROOT / "examples" / "field-vernacular-git-line")
    good = collect_errors(ROOT / "examples" / "field-vernacular-git-branch")
    if not bad:
        print("ASSERT:FAIL git nickname specimen did not NOT_MET")
        return 1
    if good:
        print("ASSERT:FAIL branch specimen did not MET")
        print(good)
        return 1
    print("ASSERT:PASS git nickname NOT_MET; branch MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
