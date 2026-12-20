#!/usr/bin/env python3
"""Adapter for nouns.goal_md.goal_md."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.goal_md.goal_md import *  # noqa: F403


if __name__ == "__main__":
    raise SystemExit(main())
