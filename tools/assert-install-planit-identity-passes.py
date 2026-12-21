#!/usr/bin/env python3
"""Adapter: installed Planit matches the hub registry after local install."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.assert_install_planit_identity_passes.assert_install_planit_identity_passes import *  # noqa: F403

if __name__ == "__main__":
    raise SystemExit(main())
