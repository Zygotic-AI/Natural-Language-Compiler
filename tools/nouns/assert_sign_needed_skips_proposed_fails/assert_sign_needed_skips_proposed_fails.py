"""Known-bad: a Proposed ADR must not be selected for sign-needed."""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

_ADR_REL = "adrs/9999-sign-needed-proposed.md"
_BODY = (
    "# ADR 9999 — Sign-needed Proposed fixture\n"
    "\n"
    "- Status: Proposed\n"
    "- Date: 2026-12-20\n"
    "- Deciders: Human manager\n"
    "\n"
    "## Context\n"
    "\n"
    "Fixture.\n"
    "\n"
    "## Decision\n"
    "\n"
    "Fixture.\n"
    "\n"
    "## Consequences\n"
    "\n"
    "Fixture.\n"
)


def _tree() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="sign-needed-proposed-"))
    dest = tmp / _ADR_REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(_BODY, encoding="utf-8")
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.sign_needed.sign_needed import (
        documents_needing_signature,
        documents_that_should_be_signed,
        run,
    )

    tree = _tree()
    should = documents_that_should_be_signed(tree)
    if _ADR_REL in should:
        print("ASSERT:FAIL Proposed ADR is in documents_that_should_be_signed")
        return 1
    need = documents_needing_signature(tree)
    if _ADR_REL in need:
        print("ASSERT:FAIL Proposed ADR is in documents_needing_signature")
        return 1
    before = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    code = run(tree, dry_run=True)
    after = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    if code != 0:
        print("ASSERT:FAIL dry-run on Proposed-only tree should exit 0")
        return 1
    if after - before:
        print("ASSERT:FAIL dry-run wrote an approval sidecar")
        return 1
    print("ASSERT:PASS Proposed ADR is not signed by sign-needed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
