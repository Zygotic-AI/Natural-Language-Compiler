"""Known-bad: a .github workflow with no Implements tag must NOT_MET."""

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
            "# ADR 0001\n\n- Status: Proposed\n- Decision-point: one-point\n\n## Decision\n\nx\n",
            encoding="utf-8",
        )
        wf = tree / ".github" / "workflows"
        wf.mkdir(parents=True)
        (wf / "ci.yml").write_text(
            "name: ci\non: push\njobs:\n  t:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo hi\n",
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
            print("ASSERT:FAIL untagged workflow must NOT_MET")
            print(out)
            return 1
        if "Implements" not in out:
            print("ASSERT:FAIL expected Implements in violations")
            print(out)
            return 1
    print("ASSERT:PASS workflow without Implements is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
