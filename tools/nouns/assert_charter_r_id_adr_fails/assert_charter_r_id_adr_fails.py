"""Known-bad: one ADR ratifying two R-ids must NOT_MET."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY = sys.executable
FITNESS = ROOT / "tools" / "fitness-charter-r-id-adr.py"


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        tree = Path(td)
        (tree / "CHARTER.md").write_text("**R1.** one\n\n**R2.** two\n", encoding="utf-8")
        adrs = tree / "adrs"
        adrs.mkdir()
        (adrs / "0001-one.md").write_text(
            "# ADR 0001\n\n- Status: Proposed\n- Decision-point: r1\n- Ratifies: R1, R2\n\n## Decision\n\nx\n",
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
            print("ASSERT:FAIL clustered Ratifies must NOT_MET")
            print(out)
            return 1
    print("ASSERT:PASS clustered R-id ratification is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
