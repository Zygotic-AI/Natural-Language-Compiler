"""Known-bad: Proposed ADR with no sidecar is on the Proposed bucket."""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

_ADR_REL = "adrs/9999-need-signature-fixture.md"
_BODY = (
    "# ADR 9999 — Need signature fixture\n"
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


def _tree_with_proposed_missing() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="adr-need-sig-proposed-"))
    dest = tmp / _ADR_REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(_BODY, encoding="utf-8")
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.adr_need_signature.adr_need_signature import adr_need_signature_rows

    tree = _tree_with_proposed_missing()
    before = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    rows = adr_need_signature_rows(tree)
    after = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    if after - before:
        print("ASSERT:FAIL list wrote an approval sidecar")
        return 1
    proposed = [row for row in rows if row.rel == _ADR_REL and row.bucket == "Proposed"]
    if not proposed:
        print("ASSERT:FAIL expected Proposed missing-sidecar ADR on the list")
        print(repr(rows))
        return 1
    if proposed[0].reason != "missing sidecar":
        print("ASSERT:FAIL expected missing sidecar reason")
        print(proposed[0].reason)
        return 1
    accepted = [row for row in rows if row.rel == _ADR_REL and row.bucket == "Accepted"]
    if accepted:
        print("ASSERT:FAIL Proposed ADR listed in Accepted bucket")
        return 1
    print("ASSERT:PASS Proposed missing sidecar is on the need-signature Proposed bucket")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
