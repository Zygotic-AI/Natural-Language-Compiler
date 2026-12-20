"""Landmine NLC-0025-04: validator refuses skip-list-growth packets; occupancy recut stays MET."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VALIDATOR = ROOT / "tools" / "validate-rca-packet.py"
GROWTH = ROOT / "examples" / "rca-packet-skip-list-growth" / "kb-skip-list-growth.json"
SILENT = ROOT / "examples" / "rca-packet-skip-list-growth" / "kb-skip-list-growth-silent.json"
RECUT = ROOT / "docs" / "rca" / "2026-12-20-planit-hash-occupancy-after-sign.packet.json"
THIS_RCA = ROOT / "docs" / "rca" / "2026-12-20-rca-closed-on-skip-list-recovery.packet.json"
NEEDLE = "fix.adds is skip-list growth: local recovery of a remaining global process loop"


def _run(path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(path)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )


def main() -> int:
    for path, label in ((GROWTH, "skip-list-growth specimen"), (SILENT, "silent twin")):
        proc = _run(path)
        if proc.returncode == 0:
            print(f"ASSERT:FAIL {label} must NOT_MET")
            return 1
        if NEEDLE not in proc.stderr:
            print(f"ASSERT:FAIL {label} must refuse with skip-list growth")
            print(proc.stderr)
            return 1
    for path, label in ((RECUT, "occupancy recut"), (THIS_RCA, "stop-test RCA")):
        proc = _run(path)
        if proc.returncode != 0:
            print(f"ASSERT:FAIL {label} must MET")
            print(proc.stderr)
            return 1
    print("ASSERT:PASS validate-rca-packet refuses skip-list growth; recut packets MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
