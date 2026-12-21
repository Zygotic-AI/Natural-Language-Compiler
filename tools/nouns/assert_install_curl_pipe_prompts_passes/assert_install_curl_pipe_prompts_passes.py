"""Known-good: documented curl | bash at a keyboard still prompts.

Stdin is a pipe (the script). /dev/tty is a terminal. CI is unset.
That is the advertised one-liner from a real keyboard. Scope and
lazy-load questions must appear on the keyboard, not be skipped
because stdin is not a TTY.
"""

from __future__ import annotations

BOUNDARY = "bba-emit"

import os
import pty
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXECUTE = ROOT / "goals" / "hub_install" / "execute.sh"
SCOPE_PROMPT = b"global or local [local]:"
LAZY_PROMPT = b"Lazy-load skills (disable-model-invocation)? Y/n"


def _install_env(home: Path, store: Path) -> dict[str, str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    env["USERPROFILE"] = str(home)
    env["NLC_INSTALL_ROOT"] = str(store)
    env["NLC_SKIP_VERIFY"] = "1"
    env.pop("NLC_INSTALL_SCOPE", None)
    env.pop("CI", None)
    env.pop("NLC_REF", None)
    env.pop("NLC_VERSION", None)
    return env


def _run_pipe_stdin_with_keyboard(home: Path, store: Path, repo: Path) -> tuple[int, str]:
    env = _install_env(home, store)
    pid, fd = pty.fork()
    if pid == 0:
        r, w = os.pipe()
        os.dup2(r, 0)
        os.close(r)
        os.close(w)
        os.chdir(str(repo))
        os.execvpe("bash", ["bash", str(EXECUTE)], env)
        os._exit(127)
    os.set_blocking(fd, False)
    buf = bytearray()
    sent_scope = False
    sent_lazy = False
    deadline = time.monotonic() + 180
    status: int | None = None
    while time.monotonic() < deadline:
        try:
            chunk = os.read(fd, 4096)
        except BlockingIOError:
            chunk = b""
        except OSError:
            chunk = b""
        if chunk:
            buf += chunk
            if not sent_scope and SCOPE_PROMPT in buf:
                os.write(fd, b"\n")
                sent_scope = True
            if sent_scope and not sent_lazy and LAZY_PROMPT in buf:
                os.write(fd, b"\n")
                sent_lazy = True
        wpid, st = os.waitpid(pid, os.WNOHANG)
        if wpid != 0:
            status = st
            break
        if not chunk:
            time.sleep(0.05)
    if status is None:
        os.kill(pid, 15)
        os.waitpid(pid, 0)
        os.close(fd)
        return 124, buf.decode(errors="replace")
    while True:
        try:
            chunk = os.read(fd, 4096)
        except (BlockingIOError, OSError):
            break
        if not chunk:
            break
        buf += chunk
    os.close(fd)
    return os.waitstatus_to_exitcode(status), buf.decode(errors="replace")


def main() -> int:
    if not EXECUTE.is_file():
        print("ASSERT:FAIL missing goals/hub_install/execute.sh")
        return 1
    with tempfile.TemporaryDirectory(prefix="nlc-curl-pipe-prompts-") as tmp:
        base = Path(tmp)
        home = base / "home"
        store = base / "store"
        repo = base / "app"
        home.mkdir()
        repo.mkdir()
        subprocess.run(["git", "init"], cwd=str(repo), check=True, capture_output=True)
        code, out = _run_pipe_stdin_with_keyboard(home, store, repo)
        if code != 0:
            print(f"ASSERT:FAIL curl|bash keyboard: install exit {code}\n{out[-1600:]}")
            return 1
        if "Install where?" not in out:
            print(f"ASSERT:FAIL curl|bash keyboard: scope prompt missing\n{out[-800:]}")
            return 1
        if "Lazy-load skills (disable-model-invocation)? Y/n" not in out:
            print(f"ASSERT:FAIL curl|bash keyboard: lazy-load prompt missing\n{out[-800:]}")
            return 1
        if "keyboard: /dev/tty" not in out:
            print(f"ASSERT:FAIL curl|bash keyboard: missing keyboard: /dev/tty\n{out[-800:]}")
            return 1
        if "INSTALL:NOT_MET" in out:
            print(f"ASSERT:FAIL curl|bash keyboard: INSTALL:NOT_MET\n{out[-1600:]}")
            return 1
        if "scope: local" not in out:
            print(f"ASSERT:FAIL curl|bash keyboard: Enter must pick local\n{out[-800:]}")
            return 1
        if "lazy-load: true" not in out:
            print(f"ASSERT:FAIL curl|bash keyboard: Enter must pick lazy-load true\n{out[-800:]}")
            return 1
    print("ASSERT:PASS curl | bash at a keyboard prompts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
