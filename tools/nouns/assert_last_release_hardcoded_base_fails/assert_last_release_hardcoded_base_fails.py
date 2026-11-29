"""Known-bad: a tools file that merge-bases against origin/release/v0.4.0 must NOT_MET."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY = sys.executable
FITNESS = ROOT / "tools" / "fitness-last-release.py"


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        tree = Path(td)
        (tree / "adrs").mkdir()
        tools = tree / "tools" / "nouns" / "fake_base"
        tools.mkdir(parents=True)
        (tools / "fake_base.py").write_text(
            '"""bad comparison base"""\n'
            "import subprocess\n"
            "subprocess.run(['git', 'merge-base', 'HEAD', 'origin/release/v0.4.0'])\n",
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
            print("ASSERT:FAIL hardcoded merge-base must NOT_MET")
            print(out)
            return 1
        if "last_release_merge_base" not in out and "origin/release" not in out:
            print("ASSERT:FAIL expected last-release violation")
            print(out)
            return 1
    print("ASSERT:PASS hardcoded last-release base is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
