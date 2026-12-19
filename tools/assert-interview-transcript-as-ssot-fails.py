#!/usr/bin/env python3
"""Landmine: raw transcript keep-list is NOT_MET."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FITNESS = ROOT / "tools" / "fitness-interview-working-set.py"


def main() -> int:
    bad = subprocess.run(
        [sys.executable, str(FITNESS), str(ROOT / "examples" / "interview-transcript-as-ssot")],
        capture_output=True,
        text=True,
        check=False,
    )
    good = subprocess.run(
        [sys.executable, str(FITNESS), str(ROOT / "examples" / "interview-working-set-ok")],
        capture_output=True,
        text=True,
        check=False,
    )
    bad_out = (bad.stdout or "") + (bad.stderr or "")
    good_out = (good.stdout or "") + (good.stderr or "")
    if bad.returncode == 0 or "RESULT:NOT_MET" not in bad_out:
        print("ASSERT:FAIL transcript-as-SSOT did not NOT_MET")
        print(bad_out)
        return 1
    if good.returncode != 0 or "RESULT:MET" not in good_out:
        print("ASSERT:FAIL keep-list specimen did not MET")
        print(good_out)
        return 1
    print("ASSERT:PASS transcript-as-SSOT refuse; keep-list MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
