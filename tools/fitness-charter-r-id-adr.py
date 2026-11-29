#!/usr/bin/env python3
"""ADR 0031: two-way R-id / ADR link."""

# nlc:decision-point=charter-ratification-program
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.charter_r_id_adr.charter_r_id_adr import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
