#!/usr/bin/env python3
"""Adapter for nouns.assert_charter_r_id_adr_fails."""

# nlc:decision-point=charter-ratification-program
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.assert_charter_r_id_adr_fails import *  # noqa: F403

if __name__ == "__main__":
    raise SystemExit(main())
