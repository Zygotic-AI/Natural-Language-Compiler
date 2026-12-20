"""Known-good: matching Accepted sidecar is not on the need-signature list."""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

_ADR_REL = "adrs/0001-zero-variance-integrity.md"
_SIDECAR_REL = "adrs/0001-zero-variance-integrity.approval.asc"
_KEY_REL = "integrity/owner-keys/richard-pickett.asc"
_TRUST_REL = "integrity/owner-keys/TRUSTED_FINGERPRINTS"
_MATCHING_DOC = (
    ROOT
    / "tools/fixtures/owner-ratification-sidecar/0001-bytes-matching-sidecar.bin"
)


def _tree_with_matching_hash() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="adr-need-sig-match-"))
    dest_adr = tmp / _ADR_REL
    dest_adr.parent.mkdir(parents=True, exist_ok=True)
    dest_adr.write_bytes(_MATCHING_DOC.read_bytes())
    for rel in (_SIDECAR_REL, _KEY_REL, _TRUST_REL):
        dest = tmp / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.adr_need_signature.adr_need_signature import adr_need_signature_rows

    tree = _tree_with_matching_hash()
    before = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    rows = adr_need_signature_rows(tree)
    after = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    if after - before:
        print("ASSERT:FAIL list wrote an approval sidecar")
        return 1
    hits = [row for row in rows if row.rel == _ADR_REL]
    if hits:
        print("ASSERT:FAIL expected matching sidecar ADR off the list")
        print(repr(hits))
        return 1
    print("ASSERT:PASS matching Accepted sidecar is not on the need-signature list")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
