#!/usr/bin/env python3
"""Landmine: upgrade refuse while Planit in progress or interview unpromoted."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.hub_update.hub_update import emit_upgrade_midflight, midflight_upgrade_blockers

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    planit = midflight_upgrade_blockers(ROOT / "examples" / "upgrade-midflight-planit")
    interview = midflight_upgrade_blockers(ROOT / "examples" / "upgrade-midflight-interview")
    if "planit-in-progress" not in planit:
        print("ASSERT:FAIL planit-in-progress not refused")
        return 1
    if not any(item.startswith("unpromoted ") for item in interview):
        print("ASSERT:FAIL unpromoted interview not refused")
        return 1
    emit_upgrade_midflight(planit)
    print("ASSERT:PASS upgrade refuse finish/abandon/migrate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
