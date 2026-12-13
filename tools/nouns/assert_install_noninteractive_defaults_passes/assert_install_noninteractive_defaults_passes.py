"""Known-good: no keyboard takes local + lazy-load and prints them.

CI=1. No NLC_INSTALL_SCOPE. Cwd is a git repo so local can succeed.
Must not prompt. Must print the defaults as taken.
"""

from __future__ import annotations

BOUNDARY = "bba-emit"

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXECUTE = ROOT / "goals" / "hub_install" / "execute.sh"


def main() -> int:
    if not EXECUTE.is_file():
        print("ASSERT:FAIL missing goals/hub_install/execute.sh")
        return 1
    with tempfile.TemporaryDirectory(prefix="nlc-noninteractive-defaults-") as tmp:
        base = Path(tmp)
        home = base / "home"
        repo = base / "app"
        home.mkdir()
        repo.mkdir()
        subprocess.run(["git", "init"], cwd=str(repo), check=True, capture_output=True)
        env = os.environ.copy()
        env["HOME"] = str(home)
        env["USERPROFILE"] = str(home)
        env["CI"] = "1"
        env["NLC_SKIP_VERIFY"] = "1"
        env.pop("NLC_INSTALL_SCOPE", None)
        env.pop("NLC_INSTALL_ROOT", None)
        env.pop("NLC_REF", None)
        env.pop("NLC_VERSION", None)
        proc = subprocess.run(
            ["bash", str(EXECUTE)],
            cwd=str(repo),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        out = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode != 0:
            print(f"ASSERT:FAIL no-keyboard defaults: install exit {proc.returncode}\n{out[-1600:]}")
            return 1
        if "Install where?" in out or "Lazy-load skills" in out:
            print(f"ASSERT:FAIL no-keyboard defaults: prompted while CI=1\n{out[-800:]}")
            return 1
        if "scope: local" not in out:
            print(f"ASSERT:FAIL no-keyboard defaults: expected scope: local\n{out[-800:]}")
            return 1
        if "lazy-load: true" not in out:
            print(f"ASSERT:FAIL no-keyboard defaults: expected lazy-load: true\n{out[-800:]}")
            return 1
        if "no keyboard: not prompting; scope=local lazy-load=true" not in out:
            print(f"ASSERT:FAIL no-keyboard defaults: missing printed defaults\n{out[-800:]}")
            return 1
        if "INSTALL:NOT_MET" in out:
            print(f"ASSERT:FAIL no-keyboard defaults: INSTALL:NOT_MET\n{out[-1600:]}")
            return 1
    print("ASSERT:PASS no keyboard takes local + lazy-load and prints them")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
