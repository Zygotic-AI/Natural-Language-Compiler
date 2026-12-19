#!/usr/bin/env python3
"""Adapter for nouns.planit_d_list.planit_d_list."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.planit_d_list.planit_d_list import *  # noqa: F403


if __name__ == "__main__":
    raise SystemExit(main())
