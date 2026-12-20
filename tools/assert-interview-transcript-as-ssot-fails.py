#!/usr/bin/env python3
"""Landmine: raw transcript keep-list is NOT_MET."""
from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.interview_working_set.interview_working_set import collect_errors  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    bad = collect_errors(ROOT / "examples" / "interview-transcript-as-ssot")
    good = collect_errors(ROOT / "examples" / "interview-working-set-ok")
    if not bad:
        print("ASSERT:FAIL transcript-as-SSOT did not NOT_MET")
        return 1
    if good:
        print("ASSERT:FAIL keep-list specimen did not MET")
        print(good)
        return 1
    print("ASSERT:PASS transcript-as-SSOT refuse; keep-list MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
