"""Known-good: Accepted numbered ADR sidecar whose Content-SHA256 matches."""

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


def _tree_with_matching_hash() -> Path:
    """Copy the live Accepted pair; 0061.2 already refuses when that pair does not verify."""
    tmp = Path(tempfile.mkdtemp(prefix="unsigned-sidecar-hash-match-"))
    for rel in (_ADR_REL, _SIDECAR_REL, _KEY_REL, _TRUST_REL):
        dest = tmp / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    return tmp


def main() -> int:
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    from nouns.hub_release.hub_release import unsigned_accepted_adrs

    errors = unsigned_accepted_adrs(_tree_with_matching_hash())
    if errors:
        print("ASSERT:FAIL expected unsigned_accepted_adrs empty on matching hash")
        print(" ".join(errors))
        return 1
    print("ASSERT:PASS Accepted numbered ADR matching sidecar Content-SHA256")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
