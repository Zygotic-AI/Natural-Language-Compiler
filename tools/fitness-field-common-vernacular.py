#!/usr/bin/env python3
"""Adapter: good git-branch specimen MET (ADR 0109). Hub-wide replace is GitHub #193."""
from __future__ import annotations

# nlc:decision-point=field-common-vernacular

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.field_common_vernacular.field_common_vernacular import (  # noqa: E402
    collect_errors,
)

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    good = collect_errors(ROOT / "examples" / "field-vernacular-git-branch")
    if good:
        for item in good:
            print(f"VIOLATION {item}")
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
