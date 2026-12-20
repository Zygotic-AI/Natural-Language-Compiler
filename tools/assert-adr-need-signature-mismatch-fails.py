#!/usr/bin/env python3
"""Adapter for nouns.assert_adr_need_signature_mismatch_fails."""
from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.assert_adr_need_signature_mismatch_fails.assert_adr_need_signature_mismatch_fails import *  # noqa: F403

if __name__ == "__main__":
    raise SystemExit(main())
