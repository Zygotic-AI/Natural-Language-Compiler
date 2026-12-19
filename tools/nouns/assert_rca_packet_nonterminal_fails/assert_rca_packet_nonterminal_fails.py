"""Landmine ADR 0025: validator refuses a packet whose fix names a non-terminal output."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BAD = ROOT / "examples" / "rca-packet-net-additive" / "kb3-nonterminal-fix.json"


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "validate-rca-packet.py"), str(BAD)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        print("ASSERT:FAIL validate-rca-packet should refuse non-terminal-fix specimen")
        return 1
    if "fix.adds must name the terminal producer, not a chain output" not in proc.stderr:
        print("ASSERT:FAIL expected terminal-producer refusal in stderr")
        print(proc.stderr)
        return 1
    print("ASSERT:PASS validate-rca-packet refuses non-terminal producer-chain fix")
    return 0
