#!/usr/bin/env python3
"""Landmine: blocks-execute default on refuses unproven depends-on."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FITNESS = ROOT / "tools" / "fitness-goal-md.py"


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(FITNESS), str(ROOT / "examples" / "goal-md-blocks-execute-on")],
        capture_output=True,
        text=True,
        check=False,
    )
    out = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0 or "RESULT:NOT_MET" not in out:
        print("ASSERT:FAIL blocks-execute default on did not NOT_MET")
        print(out)
        return 1
    print("ASSERT:PASS blocks-execute default on refuses Planit execute")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
