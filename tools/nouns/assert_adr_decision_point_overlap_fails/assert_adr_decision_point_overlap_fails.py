"""Known-bad: two current ADRs with the same Decision-point must NOT_MET."""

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
        (adrs / "0001-one.md").write_text(
            "# ADR 0001\n\n- Status: Proposed\n- Decision-point: same-point\n\n## Decision\n\nx\n",
            encoding="utf-8",
        )
        (adrs / "0002-two.md").write_text(
            "# ADR 0002\n\n- Status: Proposed\n- Decision-point: same-point\n\n## Decision\n\ny\n",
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
            print("ASSERT:FAIL duplicate Decision-point must NOT_MET")
            print(out)
            return 1
        if "same-point" not in out:
            print("ASSERT:FAIL expected same-point in violations")
            print(out)
            return 1
    print("ASSERT:PASS duplicate Decision-point is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
