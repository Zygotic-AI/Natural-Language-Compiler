#!/usr/bin/env python3
"""Landmine: integrate conflict fail-closed."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nouns.interview_integrate.interview_integrate import integrate

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    try:
        integrate(ROOT / "examples" / "interview-integrate-conflict", "run1", "conflict")
    except ValueError as exc:
        if "conflict" in str(exc).lower():
            print("ASSERT:PASS integrate conflict refuse")
            return 0
        print(f"ASSERT:FAIL unexpected ValueError {exc}")
        return 1
    print("ASSERT:FAIL integrate allowed a conflict")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
