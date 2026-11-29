"""Known-bad: Planit skill bytes changed without a registry move must FAIL."""

from __future__ import annotations

# nlc:decision-point=check-tests-exactly-its-claim

BOUNDARY = "bba-emit"

import json
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

from nouns.mandated_paths.mandated_paths import (  # noqa: E402
    CANONICAL_PATH,
    EVIDENCE_REL,
    REGISTRY_REL,
    pin_move_errors,
)


def _mini_tree() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="skill-bytes-no-registry-"))
    skill_src = ROOT / CANONICAL_PATH
    registry_src = ROOT / REGISTRY_REL
    dest_skill = tmp / CANONICAL_PATH
    dest_reg = tmp / REGISTRY_REL
    dest_ev = tmp / EVIDENCE_REL
    dest_skill.parent.mkdir(parents=True)
    dest_reg.parent.mkdir(parents=True)
    dest_ev.parent.mkdir(parents=True)
    dest_skill.write_text(
        skill_src.read_text(encoding="utf-8") + "\n<!-- skill bytes moved -->\n",
        encoding="utf-8",
    )
    shutil.copyfile(registry_src, dest_reg)
    registry = json.loads(registry_src.read_text(encoding="utf-8"))
    dest_ev.write_text(
        json.dumps(
            {
                "planit_skill_path": registry.get("canonical_path"),
                "planit_skill_sha256": registry.get("content_sha256"),
                "source_tree_sha256": "a" * 64,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return tmp


def main() -> int:
    hub = _mini_tree()
    errors = pin_move_errors(hub, changed=[CANONICAL_PATH])
    joined = "\n".join(errors)
    if not errors:
        print("ASSERT:FAIL expected mandate-pins refuse when skill bytes move without registry")
        return 1
    if "identity registry" not in joined and "did not move" not in joined:
        print("ASSERT:FAIL missing registry-move refuse")
        print(joined)
        return 1
    print("ASSERT:PASS skill bytes without registry move are refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
