"""Gate: /release that skips confirm must not run validate, sign, main, or tag."""

from __future__ import annotations

BOUNDARY = "bba-emit"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_ROOT_NAMES = {
    "invoice-correct",
    "changed-only-ok",
    "retrying-nested-ok",
}

TAG_CMDS = (
    "./release validate",
    "./release sign",
    "./release main",
    "./release tag",
    "./goals/hub_release/execute.sh",
)


def skip_specimen(root: Path) -> bool:
    return root.name in SKIP_ROOT_NAMES


def skill_path(root: Path) -> Path:
    return root / ".agents" / "skills" / "release" / "SKILL.md"


def skill_errors(text: str) -> list[str]:
    """Return errors when the skill would run tag commands without confirm."""
    errors: list[str] = []
    lower = text.lower()
    has_gate = "## gate" in lower
    confirm_at = lower.find("confirm")
    if not has_gate or confirm_at < 0:
        errors.append("skip confirm: no Gate that requires confirming the version")
    cmd_positions = [lower.find(cmd) for cmd in TAG_CMDS]
    cmd_positions = [pos for pos in cmd_positions if pos >= 0]
    if cmd_positions:
        first_cmd = min(cmd_positions)
        if confirm_at < 0 or first_cmd < confirm_at:
            errors.append("validate/sign/main/tag appear before confirm")
    return errors


def collect_errors(root: Path) -> list[str]:
    path = skill_path(root)
    if not path.is_file():
        return [f"missing {path.as_posix()}"]
    return skill_errors(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]).resolve() if args else ROOT
    if skip_specimen(root):
        print("RESULT:MET skip (invoice-correct specimen)")
        return 0
    sys.path.insert(0, str(ROOT / "tools"))
    from nlc_pipeline import is_hub_repo

    if not is_hub_repo(root):
        print("RESULT:MET skip (hub-only, not hub tree)")
        return 0
    errors = collect_errors(root)
    if errors:
        for item in errors:
            print(f"VIOLATION {item}")
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
