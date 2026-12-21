"""ADR 0060: install scope prompt and PATH dispatch are present in launchers."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

from fitness_hub_source import read_tool

ROOT = Path(__file__).resolve().parents[3]
LANDMINES = (
    "assert-install-local-dispatch-passes.py",
    "assert-install-local-pin-passes.py",
    "assert-install-local-outside-repo-fails.py",
    "assert-install-foreign-skills-passes.py",
    "assert-install-local-doctor-passes.py",
    "assert-install-planit-identity-passes.py",
    "assert-install-curl-pipe-prompts-passes.py",
    "assert-install-noninteractive-defaults-passes.py",
)


def main() -> int:
    _ = sys.argv[1:]
    violations: list[str] = []
    ci = read_tool("tools/ci_fitness.py")
    for name in LANDMINES:
        if name not in ci:
            violations.append(f"ci_fitness must run {name}")
    sh = read_tool("goals/hub_install/execute.sh")
    ps1 = read_tool("goals/hub_install/execute.ps1")
    launcher = read_tool("scripts/nlc-launcher.sh")
    cmd = read_tool("scripts/nlc-launcher.cmd")
    lock = read_tool("tools/nouns/lock_validate/lock_validate.py")
    dist = read_tool("tools/nouns/nlc_distribution/nlc_distribution.py")
    preflight = read_tool("tools/nouns/preflight/preflight.py")
    cli = read_tool("tools/nouns/nlc_hub_cli/nlc_hub_cli.py")
    for rel, text, needles in (
        (
            "goals/hub_install/execute.sh",
            sh,
            (
                "--local",
                "--global",
                "NLC_INSTALL_SCOPE",
                "/dev/tty",
                "install_has_keyboard",
                "-c /dev/tty",
                "rev-parse --show-toplevel",
                "skills_staging",
                "Lazy-load skills (disable-model-invocation)? Y/n",
                "global or local [local]:",
                "no keyboard: not prompting;",
                "SCOPE:-local",
                "planit/SKILL.md",
                "planit-identity",
                "installed Planit bytes do not match integrity/planit-skill-registry.json",
            ),
        ),
        (
            "goals/hub_install/execute.ps1",
            ps1,
            (
                "NLC_INSTALL_SCOPE",
                "local",
                "Test-InstallHasKeyboard",
                "SkillsStaging",
                "nlc-launcher.cmd",
                "Lazy-load skills (disable-model-invocation)? Y/n",
                "global or local [local]",
                "no keyboard: not prompting;",
                "planit/SKILL.md",
                "planit-identity",
                "installed Planit bytes do not match integrity/planit-skill-registry.json",
            ),
        ),
        (
            "scripts/nlc-launcher.sh",
            launcher,
            ("global", "exec", ".nlc/lock.json"),
        ),
        (
            "scripts/nlc-launcher.cmd",
            cmd,
            ("store", "project", "nlc.py"),
        ),
        (
            "tools/nouns/lock_validate/lock_validate.py",
            lock,
            ("project", "workspace", "user"),
        ),
        (
            "tools/nouns/nlc_distribution/nlc_distribution.py",
            dist,
            ("resolve_skills_root_for_lock", "lock_store_for_project", "store", "project"),
        ),
        (
            "tools/nouns/preflight/preflight.py",
            preflight,
            ("resolve_skills_root_for_lock", "lock-unreadable"),
        ),
        (
            "tools/nouns/nlc_hub_cli/nlc_hub_cli.py",
            cli,
            ("doctor_fix_command", "lock_store_for_project", "--local", "--global"),
        ),
    ):
        for needle in needles:
            if needle not in text:
                violations.append(f"{rel} missing {needle!r}")
    if 'Path.home() / ".agents"' in preflight:
        violations.append("preflight still hard-codes home skills")
    if "[[ -t 0 ]]" in sh or "&& -t 0" in sh:
        violations.append("execute.sh still treats stdin TTY as the keyboard")
    if "[Console]::IsInputRedirected" in ps1:
        violations.append("execute.ps1 still treats redirected stdin as no keyboard")
    if "bash \"${skill_check_goal}\" --root \"${AGENTS_SKILLS}\"" in sh:
        violations.append("execute.sh still grades mixed AGENTS_SKILLS")
    if "--root $AgentsSkills" in ps1 and "SkillsStaging" not in ps1:
        violations.append("execute.ps1 still grades mixed AgentsSkills")
    skip_idx = sh.find('if [[ -z "${NLC_SKIP_VERIFY:-}" ]]')
    identity_call = sh.find('verify_installed_planit_identity "${AGENTS_SKILLS}/planit/SKILL.md"')
    if identity_call < 0:
        violations.append("execute.sh must run planit-identity on the destination Planit file")
    elif skip_idx >= 0 and identity_call > skip_idx:
        violations.append("execute.sh must not hide Planit identity behind NLC_SKIP_VERIFY")
    ps_skip = ps1.find("if (-not $env:NLC_SKIP_VERIFY)")
    ps_identity = ps1.find("Confirm-InstalledPlanitIdentity -Loaded $AgentsPlanit")
    if ps_identity < 0:
        violations.append("execute.ps1 must run planit-identity on the destination Planit file")
    elif ps_skip >= 0 and ps_identity > ps_skip:
        violations.append("execute.ps1 must not hide Planit identity behind NLC_SKIP_VERIFY")
    for v in violations:
        print(f"VIOLATION {v}")
    if violations:
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
