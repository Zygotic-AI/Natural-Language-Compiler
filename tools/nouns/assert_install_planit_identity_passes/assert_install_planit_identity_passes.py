"""Known-good: non-interactive local install leaves Planit identity-locked.

Identity runs even when NLC_SKIP_VERIFY=1. A one-byte dest edit is NOT_MET.
Other hub skills still follow the lazy-load flag.
"""

from __future__ import annotations

BOUNDARY = "bba-emit"

import hashlib
import json
import os
import pty
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXECUTE = ROOT / "goals" / "hub_install" / "execute.sh"
PROMPT = "Lazy-load skills (disable-model-invocation)? y/N"
REGISTRY = ROOT / "integrity" / "planit-skill-registry.json"


def _invocation_flag(path: Path) -> str | None:
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("disable-model-invocation:"):
            return line.split(":", 1)[1].strip()
    return None


def _registry_hash() -> str:
    payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return str(payload["content_sha256"])


def _file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _install_env(home: Path, repo: Path, *, ci: bool) -> dict[str, str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    env["USERPROFILE"] = str(home)
    env["NLC_INSTALL_SCOPE"] = "local"
    env["NLC_SKIP_VERIFY"] = "1"
    env.pop("NLC_INSTALL_ROOT", None)
    env.pop("NLC_REF", None)
    env.pop("NLC_VERSION", None)
    if ci:
        env["CI"] = "1"
    else:
        env.pop("CI", None)
    return env


def _prepare_repo(repo: Path) -> None:
    repo.mkdir(parents=True)
    subprocess.run(["git", "init"], cwd=str(repo), check=True, capture_output=True)
    (repo / ".cursor").mkdir()


def _run_identity(repo: Path, loaded: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(repo / "nlc"), "planit-identity", "--loaded", str(loaded)],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


def _other_skill(repo: Path) -> Path:
    return repo / ".agents" / "skills" / "interview" / "SKILL.md"


def _test_noninteractive_local(base: Path) -> str | None:
    home = base / "home-ci"
    repo = base / "app-ci"
    home.mkdir()
    _prepare_repo(repo)
    proc = subprocess.run(
        ["bash", str(EXECUTE), "--local"],
        cwd=str(repo),
        env=_install_env(home, repo, ci=True),
        capture_output=True,
        text=True,
        check=False,
    )
    out = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode != 0:
        return f"noninteractive local: install exit {proc.returncode}\n{out[-1600:]}"
    if PROMPT in out:
        return f"noninteractive local: prompted while CI=1\n{out[-800:]}"
    if "INSTALL:NOT_MET" in out:
        return f"noninteractive local: INSTALL:NOT_MET in output\n{out[-1600:]}"
    if "PLANIT_IDENTITY:MET" not in out:
        return f"noninteractive local: identity did not run (NLC_SKIP_VERIFY must not skip it)\n{out[-1600:]}"
    agents = repo / ".agents" / "skills" / "planit" / "SKILL.md"
    cursor = repo / ".cursor" / "skills" / "planit" / "SKILL.md"
    if not agents.is_file():
        return f"noninteractive local: missing {agents}"
    if not cursor.is_file():
        return f"noninteractive local: missing {cursor}"
    expected = _registry_hash()
    if _file_hash(agents) != expected:
        return f"noninteractive local: agents planit hash {_file_hash(agents)} != {expected}"
    if _file_hash(cursor) != expected:
        return f"noninteractive local: cursor planit hash {_file_hash(cursor)} != {expected}"
    if _invocation_flag(_other_skill(repo)) != "false":
        return (
            "noninteractive local: other hub skill flag "
            f"{_invocation_flag(_other_skill(repo))!r}, expected 'false'"
        )
    met = _run_identity(repo, agents)
    met_out = (met.stdout or "") + (met.stderr or "")
    if met.returncode != 0 or "PLANIT_IDENTITY:MET" not in met_out:
        return f"noninteractive local: loaded agents identity must MET\n{met_out[-1600:]}"
    cursor_met = _run_identity(repo, cursor)
    cursor_out = (cursor_met.stdout or "") + (cursor_met.stderr or "")
    if cursor_met.returncode != 0 or "PLANIT_IDENTITY:MET" not in cursor_out:
        return f"noninteractive local: loaded cursor identity must MET\n{cursor_out[-1600:]}"
    original = agents.read_bytes()
    agents.write_bytes(original + b"x")
    missed = _run_identity(repo, agents)
    miss_out = (missed.stdout or "") + (missed.stderr or "")
    agents.write_bytes(original)
    if missed.returncode == 0 or "PLANIT_IDENTITY:NOT_MET" not in miss_out:
        return f"noninteractive local: one-byte edit must NOT_MET\n{miss_out[-1600:]}"
    return None


def _run_install_answer(home: Path, repo: Path, answer: bytes) -> tuple[int, str]:
    env = _install_env(home, repo, ci=False)
    pid, fd = pty.fork()
    if pid == 0:
        os.chdir(repo)
        os.execvpe("bash", ["bash", str(EXECUTE), "--local"], env)
        os._exit(127)
    os.set_blocking(fd, False)
    buf = bytearray()
    sent = False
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
            if not sent and PROMPT.encode() in buf:
                os.write(fd, answer)
                sent = True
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


def _test_lazy_on_other_skill(base: Path) -> str | None:
    home = base / "home-yes"
    repo = base / "app-yes"
    home.mkdir()
    _prepare_repo(repo)
    code, out = _run_install_answer(home, repo, b"y\n")
    if code != 0:
        return f"lazy on: install exit {code}\n{out[-1600:]}"
    if PROMPT not in out:
        return f"lazy on: prompt missing\n{out[-800:]}"
    if "lazy-load: true" not in out:
        return f"lazy on: missing lazy-load: true\n{out[-800:]}"
    if _invocation_flag(_other_skill(repo)) != "true":
        return (
            "lazy on: other hub skill flag "
            f"{_invocation_flag(_other_skill(repo))!r}, expected 'true'"
        )
    planit = repo / ".agents" / "skills" / "planit" / "SKILL.md"
    if _invocation_flag(planit) != "true":
        return f"lazy on: planit flag {_invocation_flag(planit)!r}, expected 'true'"
    if _file_hash(planit) != _registry_hash():
        return "lazy on: planit bytes must still match the registry"
    return None


def main() -> int:
    if not EXECUTE.is_file():
        print("ASSERT:FAIL missing goals/hub_install/execute.sh")
        return 1
    if not REGISTRY.is_file():
        print("ASSERT:FAIL missing integrity/planit-skill-registry.json")
        return 1
    with tempfile.TemporaryDirectory(prefix="nlc-planit-identity-install-") as tmp:
        base = Path(tmp)
        for err in (_test_noninteractive_local(base), _test_lazy_on_other_skill(base)):
            if err:
                print(f"ASSERT:FAIL {err}")
                return 1
    print("ASSERT:PASS installed Planit matches registry; other skills follow lazy-load")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
