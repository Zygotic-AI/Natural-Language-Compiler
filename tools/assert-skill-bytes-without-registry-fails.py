#!/usr/bin/env python3
"""Adapter for nouns.assert_skill_bytes_without_registry_fails."""

# nlc:decision-point=check-tests-exactly-its-claim
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.assert_skill_bytes_without_registry_fails.assert_skill_bytes_without_registry_fails import *  # noqa: F403

if __name__ == "__main__":
    raise SystemExit(main())
