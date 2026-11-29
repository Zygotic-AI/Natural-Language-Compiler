"""Known-bad: evidence planit_skill_sha256 differing from the registry must FAIL."""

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
    tmp = Path(tempfile.mkdtemp(prefix="evidence-sha-mismatch-"))
    skill_src = ROOT / CANONICAL_PATH
    registry_src = ROOT / REGISTRY_REL
    dest_skill = tmp / CANONICAL_PATH
    dest_reg = tmp / REGISTRY_REL
    dest_ev = tmp / EVIDENCE_REL
    dest_skill.parent.mkdir(parents=True)
    dest_reg.parent.mkdir(parents=True)
    dest_ev.parent.mkdir(parents=True)
    dest_skill.write_bytes(skill_src.read_bytes())
    shutil.copyfile(registry_src, dest_reg)
    dest_ev.write_text(
        json.dumps(
            {
                "planit_skill_path": CANONICAL_PATH,
                "planit_skill_sha256": "0" * 64,
                "source_tree_sha256": "1" * 64,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return tmp


def main() -> int:
    hub = _mini_tree()
    errors = pin_move_errors(hub, changed=[EVIDENCE_REL])
    joined = "\n".join(errors)
    if not errors:
        print("ASSERT:FAIL expected mandate-pins refuse when evidence hash differs")
        return 1
    if "planit_skill_sha256 does not match registry content_sha256" not in joined:
        print("ASSERT:FAIL missing evidence hash mismatch")
        print(joined)
        return 1
    print("ASSERT:PASS evidence planit_skill_sha256 mismatch is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
