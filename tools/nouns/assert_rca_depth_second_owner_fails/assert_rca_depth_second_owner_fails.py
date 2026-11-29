"""Known-bad: RCA procedure that restates depth instead of pointing at 0025 must NOT_MET."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY = sys.executable
FITNESS = ROOT / "tools" / "fitness-adr-decision-point-register.py"


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        tree = Path(td)
        adrs = tree / "adrs"
        adrs.mkdir()
        (adrs / "0025-depth.md").write_text(
            "# ADR 0025\n\n- Status: Proposed\n- Decision-point: rca-depth\n\n## Decision\n\nstop at NLC\n",
            encoding="utf-8",
        )
        std = tree / ".agents" / "skills" / "planit" / "references"
        std.mkdir(parents=True)
        (std / "root-cause-analysis-standard.md").write_text(
            "# RCA\n\nIt does not stop at this repository.\n",
            encoding="utf-8",
        )
        proc = subprocess.run(
            [PY, str(FITNESS), str(tree)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        out = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode == 0 or "RESULT:NOT_MET" not in out:
            print("ASSERT:FAIL second RCA-depth owner must NOT_MET")
            print(out)
            return 1
    print("ASSERT:PASS second RCA-depth owner is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
