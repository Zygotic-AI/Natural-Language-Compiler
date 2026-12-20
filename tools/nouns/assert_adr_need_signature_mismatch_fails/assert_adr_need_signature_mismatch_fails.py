"""Known-bad: Accepted ADR sidecar whose Content-SHA256 does not match is on the list."""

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


def _tree_with_hash_mismatch() -> Path:
    """Copy a verifying Accepted pair, then change the document so Content-SHA256 mismatches."""
    tmp = Path(tempfile.mkdtemp(prefix="adr-need-sig-mismatch-"))
    for rel in (_ADR_REL, _SIDECAR_REL, _KEY_REL, _TRUST_REL):
        dest = tmp / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    adr = tmp / _ADR_REL
    adr.write_bytes(adr.read_bytes() + b"\n")
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.adr_need_signature.adr_need_signature import adr_need_signature_rows

    tree = _tree_with_hash_mismatch()
    before = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    rows = adr_need_signature_rows(tree)
    after = {p.as_posix() for p in tree.rglob("*.approval.asc")}
    if after - before:
        print("ASSERT:FAIL list wrote an approval sidecar")
        return 1
    accepted = [row for row in rows if row.rel == _ADR_REL and row.bucket == "Accepted"]
    if not accepted:
        print("ASSERT:FAIL expected Accepted hash-mismatch ADR on the list")
        print(repr(rows))
        return 1
    if accepted[0].reason != "Content-SHA256 mismatch":
        print("ASSERT:FAIL expected Content-SHA256 mismatch reason")
        print(accepted[0].reason)
        return 1
    print("ASSERT:PASS Accepted sidecar hash mismatch is on the need-signature list")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
