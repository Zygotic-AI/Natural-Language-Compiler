#!/usr/bin/env python3
"""Landmine: missing D-list is NOT_MET; empty array is MET."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FITNESS = ROOT / "tools" / "fitness-planit-d-list.py"


def _run(rel: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(FITNESS), str(ROOT / rel)],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def main() -> int:
    missing_code, missing_out = _run("examples/planit-d-list-missing")
    empty_code, empty_out = _run("examples/planit-d-list-empty")
    if missing_code == 0 or "RESULT:NOT_MET" not in missing_out:
        print("ASSERT:FAIL missing D-list did not NOT_MET")
        print(missing_out)
        return 1
    if empty_code != 0 or "RESULT:MET" not in empty_out:
        print("ASSERT:FAIL empty D-list did not MET")
        print(empty_out)
        return 1
    print("ASSERT:PASS missing D-list NOT_MET; empty array MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
