"""Known-bad: Accepted numbered ADR sidecar whose Content-SHA256 does not match."""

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
    tmp = Path(tempfile.mkdtemp(prefix="unsigned-sidecar-hash-mismatch-"))
    for rel in (_ADR_REL, _SIDECAR_REL, _KEY_REL, _TRUST_REL):
        dest = tmp / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    adr = tmp / _ADR_REL
    adr.write_bytes(adr.read_bytes() + b"\n")
    return tmp


def main() -> int:
    sys_path_root = ROOT / "tools"
    import sys

    sys.path.insert(0, str(sys_path_root))
    from nouns.hub_release.hub_release import unsigned_accepted_adrs

    errors = unsigned_accepted_adrs(_tree_with_hash_mismatch())
    joined = " ".join(errors)
    if not errors:
        print("ASSERT:FAIL expected unsigned_accepted_adrs nonempty on hash mismatch")
        return 1
    if "Content-SHA256 mismatch" not in joined:
        print("ASSERT:FAIL missing Content-SHA256 mismatch")
        print(joined)
        return 1
    print("ASSERT:PASS Accepted numbered ADR sidecar hash mismatch is refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
