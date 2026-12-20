"""Known-bad: sign-needed without the owner secret key must refuse and write nothing."""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

_ADR_REL = "adrs/0001-zero-variance-integrity.md"
_KEY_REL = "integrity/owner-keys/richard-pickett.asc"
_TRUST_REL = "integrity/owner-keys/TRUSTED_FINGERPRINTS"


def _tree() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="sign-needed-no-secret-"))
    dest = tmp / _ADR_REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        "# ADR 0001 — Fixture\n\n- Status: Accepted\n- Date: 2026-12-20\n- Deciders: Human manager\n\n"
        "## Context\n\nFixture.\n\n## Decision\n\nFixture.\n\n## Consequences\n\nFixture.\n",
        encoding="utf-8",
    )
    for rel in (_KEY_REL, _TRUST_REL):
        target = tmp / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, target)
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.sign_needed.sign_needed import run

    tree = _tree()
    home = Path(tempfile.mkdtemp(prefix="empty-gnupg-"))
    os.environ["GNUPGHOME"] = str(home)
    before = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    code = run(tree, dry_run=False)
    after = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    if code == 0:
        print("ASSERT:FAIL expected refuse when secret key is absent")
        return 1
    if after - before:
        print("ASSERT:FAIL refused sign-needed still wrote a sidecar")
        return 1
    print("ASSERT:PASS sign-needed refuses without the owner secret key")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
