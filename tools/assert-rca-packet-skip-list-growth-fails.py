#!/usr/bin/env python3
"""Landmine NLC-0025-04: validator refuses skip-list-growth packets."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.assert_rca_packet_skip_list_growth_fails import *  # noqa: F403


if __name__ == "__main__":
    sys.exit(main())
