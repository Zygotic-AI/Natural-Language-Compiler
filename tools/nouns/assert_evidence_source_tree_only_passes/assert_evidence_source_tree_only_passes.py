"""Known-good: only source_tree_sha256 changed on the evidence file must PASS."""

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
    tmp = Path(tempfile.mkdtemp(prefix="evidence-source-tree-only-"))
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
    registry = json.loads(registry_src.read_text(encoding="utf-8"))
    dest_ev.write_text(
        json.dumps(
            {
                "planit_skill_path": registry.get("canonical_path"),
                "planit_skill_sha256": registry.get("content_sha256"),
                "source_tree_sha256": "f" * 64,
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
    if errors:
        print("ASSERT:FAIL source_tree-only evidence change must not require registry move")
        print("\n".join(errors))
        return 1
    print("ASSERT:PASS source_tree-only evidence change leaves Planit identity unmoved")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
