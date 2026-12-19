#!/usr/bin/env python3
"""Landmine: open GCARR + bind_ready is NOT_MET."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FITNESS = ROOT / "tools" / "fitness-gcarr-board.py"


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(FITNESS), str(ROOT / "examples" / "gcarr-board-open-bind-ready")],
        capture_output=True,
        text=True,
        check=False,
    )
    out = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0 or "RESULT:NOT_MET" not in out:
        print("ASSERT:FAIL open GCARR + bind_ready did not NOT_MET")
        print(out)
        return 1
    print("ASSERT:PASS open GCARR refuses bind_ready")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
