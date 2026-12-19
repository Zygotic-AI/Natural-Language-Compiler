"""Known-good: after --local, doctor PASSes with empty ~/.agents/skills.

ADR 0060: doctor/preflight resolve skills from .nlc/lock.json store, not Path.home().
Also FAIL if store=project, repo skills are gone, and home skills exist (must not
use the home folder).
"""

from __future__ import annotations

BOUNDARY = "bba-emit"

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXECUTE = ROOT / "goals" / "hub_install" / "execute.sh"


def _tools_on_path() -> None:
    tools = str(ROOT / "tools")
    if tools not in sys.path:
        sys.path.insert(0, tools)


def _check_resolver_unit() -> str | None:
    _tools_on_path()
    from nlc_distribution import resolve_skills_root_for_lock

    with tempfile.TemporaryDirectory(prefix="nlc-skills-root-") as tmp:
        home = Path(tmp) / "home"
        home.mkdir()
        env_home = os.environ.get("HOME")
        os.environ["HOME"] = str(home)
        try:
            hub = Path(tmp) / "hub"
            (hub / "tools").mkdir(parents=True)
            (hub / "tools" / "nlc.py").write_text("# stub\n", encoding="utf-8")
            (hub / "integrity").mkdir()
            (hub / "integrity" / "nlc-install-hashes.json").write_text("{}\n", encoding="utf-8")
            if resolve_skills_root_for_lock(hub) != hub / ".agents" / "skills":
                return "resolver: hub checkout must use repo skills"
            app = Path(tmp) / "app"
            (app / ".nlc").mkdir(parents=True)
            (app / ".nlc" / "lock.json").write_text(
                json.dumps({"schema": 1, "hub": "0.9.2", "store": "project", "store_path": ".nlc"})
                + "\n",
                encoding="utf-8",
            )
            if resolve_skills_root_for_lock(app) != app / ".agents" / "skills":
                return "resolver: store=project must use repo skills"
            user_app = Path(tmp) / "user-app"
            (user_app / ".nlc").mkdir(parents=True)
            (user_app / ".nlc" / "lock.json").write_text(
                json.dumps({"schema": 1, "hub": "0.9.2", "store": "user"}) + "\n",
                encoding="utf-8",
            )
            if resolve_skills_root_for_lock(user_app) != home / ".agents" / "skills":
                return "resolver: store=user must use home skills"
        finally:
            if env_home is None:
                os.environ.pop("HOME", None)
            else:
                os.environ["HOME"] = env_home
    return None


def _check_unreadable_lock() -> str | None:
    _tools_on_path()
    from nlc_distribution import lock_store_for_project, resolve_skills_root_for_lock
    from nlc_preflight import preflight_issues
    from nouns.nlc_hub_cli.nlc_hub_cli import doctor_fix_command

    with tempfile.TemporaryDirectory(prefix="nlc-lock-unreadable-") as tmp:
        home = Path(tmp) / "home"
        home.mkdir()
        env_home = os.environ.get("HOME")
        os.environ["HOME"] = str(home)
        try:
            app = Path(tmp) / "app"
            (app / ".nlc").mkdir(parents=True)
            (app / ".nlc" / "lock.json").write_text("{not-json", encoding="utf-8")
            try:
                lock_store_for_project(app)
                return "store reader: unreadable lock must raise"
            except ValueError:
                pass
            try:
                root = resolve_skills_root_for_lock(app)
                return f"resolver: unreadable lock must raise, got {root}"
            except ValueError:
                pass
            try:
                doctor_fix_command(app, hub=ROOT)
                return "doctor fix: unreadable lock must raise, not --global"
            except ValueError:
                pass
            issues = preflight_issues(ROOT, app)
            if not any(i.get("id") == "lock-unreadable" for i in issues):
                return f"preflight: unreadable lock must report lock-unreadable, got {issues}"
            if any("Agent skills are missing" in i.get("problem", "") for i in issues):
                return "preflight: unreadable lock must not check home skills"
        finally:
            if env_home is None:
                os.environ.pop("HOME", None)
            else:
                os.environ["HOME"] = env_home
    return None


def _check_doctor_fix_argv() -> str | None:
    _tools_on_path()
    from nouns.nlc_hub_cli.nlc_hub_cli import doctor_fix_command

    with tempfile.TemporaryDirectory(prefix="nlc-doctor-fix-argv-") as tmp:
        project = Path(tmp) / "app"
        (project / ".nlc").mkdir(parents=True)
        (project / ".nlc" / "lock.json").write_text(
            json.dumps({"schema": 1, "hub": "0.9.2", "store": "project", "store_path": ".nlc"})
            + "\n",
            encoding="utf-8",
        )
        cmd = doctor_fix_command(project, hub=ROOT)
        if cmd is None:
            return "doctor fix: missing install script"
        argv, cwd = cmd
        if "--local" not in argv:
            return f"doctor fix: store=project must pass --local, got {argv}"
        if Path(cwd).resolve() != project.resolve():
            return f"doctor fix: cwd must be project, got {cwd}"
        (project / ".nlc" / "lock.json").write_text(
            json.dumps({"schema": 1, "hub": "0.9.2", "store": "user"}) + "\n",
            encoding="utf-8",
        )
        cmd = doctor_fix_command(project, hub=ROOT)
        if cmd is None or "--global" not in cmd[0]:
            return f"doctor fix: store=user must pass --global, got {cmd}"
    return None


def _install_env(home: Path) -> dict[str, str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    env["USERPROFILE"] = str(home)
    env["CI"] = "1"
    env["NLC_INSTALL_SCOPE"] = "local"
    env["NLC_SKIP_VERIFY"] = "1"
    env.pop("NLC_INSTALL_ROOT", None)
    return env


def _run_doctor(repo: Path, env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    nlc_py = repo / ".nlc" / "hub" / "tools" / "nlc.py"
    return subprocess.run(
        [sys.executable, str(nlc_py), "--project", str(repo), "doctor"],
        cwd=str(repo),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def main() -> int:
    err = _check_resolver_unit()
    if err:
        print(f"ASSERT:FAIL {err}")
        return 1
    err = _check_doctor_fix_argv()
    if err:
        print(f"ASSERT:FAIL {err}")
        return 1
    err = _check_unreadable_lock()
    if err:
        print(f"ASSERT:FAIL {err}")
        return 1
    if not EXECUTE.is_file():
        print("ASSERT:FAIL missing goals/hub_install/execute.sh")
        return 1
    with tempfile.TemporaryDirectory(prefix="nlc-local-doctor-") as tmp:
        home = Path(tmp) / "home"
        repo = Path(tmp) / "app"
        home.mkdir()
        repo.mkdir()
        subprocess.run(["git", "init"], cwd=str(repo), check=True, capture_output=True)
        env = _install_env(home)
        proc = subprocess.run(
            ["bash", str(EXECUTE), "--local"],
            cwd=str(repo),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        out = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode != 0:
            print("ASSERT:FAIL local install exit", proc.returncode, out[-1600:])
            return 1
        if not (repo / ".agents" / "skills" / "planit" / "SKILL.md").is_file():
            print("ASSERT:FAIL hub skills not overlaid into the repo")
            return 1
        if (home / ".agents" / "skills" / "planit" / "SKILL.md").is_file():
            print("ASSERT:FAIL local install wrote ~/.agents/skills")
            return 1
        doctor = _run_doctor(repo, env)
        doctor_out = (doctor.stdout or "") + (doctor.stderr or "")
        if doctor.returncode != 0:
            print("ASSERT:FAIL doctor after local install", doctor.returncode, doctor_out[-1600:])
            return 1
        if "Install check passed." not in (doctor.stdout or ""):
            print("ASSERT:FAIL doctor did not pass after local install", doctor_out[-800:])
            return 1
        if "skills-missing" in doctor_out or "Agent skills are missing" in doctor_out:
            print("ASSERT:FAIL doctor still reports missing skills after local install", doctor_out[-800:])
            return 1
        dest_planit = home / ".agents" / "skills" / "planit"
        dest_interview = home / ".agents" / "skills" / "interview"
        dest_planit.mkdir(parents=True)
        dest_interview.mkdir(parents=True)
        shutil.copy2(repo / ".agents" / "skills" / "planit" / "SKILL.md", dest_planit / "SKILL.md")
        shutil.copy2(
            repo / ".agents" / "skills" / "interview" / "SKILL.md", dest_interview / "SKILL.md"
        )
        shutil.rmtree(repo / ".agents" / "skills" / "planit")
        shutil.rmtree(repo / ".agents" / "skills" / "interview")
        inverse = _run_doctor(repo, env)
        inverse_out = (inverse.stdout or "") + (inverse.stderr or "")
        if inverse.returncode == 0:
            print(
                "ASSERT:FAIL doctor used home skills when repo skills were missing",
                inverse_out[-800:],
            )
            return 1
        if "Agent skills are missing" not in inverse_out:
            print("ASSERT:FAIL doctor missing-skills copy absent", inverse_out[-800:])
            return 1
    print("ASSERT:PASS doctor follows lock store after local install")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
