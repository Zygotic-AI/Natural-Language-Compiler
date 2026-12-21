"""Landmine NLC-0050-01: X2 refuses scan-root produce named by git commit."""

from __future__ import annotations

BOUNDARY = "bba-emit"

# nlc:rule=NLC-0050-01

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TOOL = ROOT / "tools" / "nlc-reverse-audit.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
COMMIT_NEEDLE = "scan-root produce uses git commit as identity"
UNBOUND_NEEDLE = "derived applicable ADR '0050' is unbound"


def _run(audit: Path, plan: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), str(audit), "--plan", str(plan)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )


def _head_short() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "--short=7", "HEAD"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return (proc.stdout or "").strip()


def _write_commit_name_fixture(tmpdir: Path, commit: str) -> tuple[Path, Path]:
    plan = {
        "steps": [
            {
                "id": "s1",
                "description": (
                    "Add known-bad specimen named by git commit "
                    f"{commit} reconstructed skip-list-growth packet"
                ),
                "produce_paths": ["examples/rca-packet-skip-list-growth/README.md"],
            }
        ],
        "actions": [
            {
                "id": "a1",
                "plan_step_id": "s1",
                "description": "emit README identified by content path only",
            }
        ],
    }
    audit = {
        "applicable_adrs": ["0050"],
        "bindings": [{"adr_id": "0050", "action_id": "a1"}],
    }
    plan_path = tmpdir / "plan.json"
    audit_path = tmpdir / "audit.json"
    plan_path.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    audit_path.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    return audit_path, plan_path


def main() -> int:
    commit = _head_short()
    with tempfile.TemporaryDirectory(prefix="nlc-x2-0050-") as raw:
        kb_audit, kb_plan = _write_commit_name_fixture(Path(raw), commit)
        proc = _run(kb_audit, kb_plan)
        if proc.returncode == 0 or "RESULT:NOT_MET" not in (proc.stdout or ""):
            print("ASSERT:FAIL commit-as-name must NOT_MET")
            print(proc.stdout)
            print(proc.stderr)
            return 1
        if COMMIT_NEEDLE not in (proc.stdout or ""):
            print("ASSERT:FAIL commit-as-name must refuse git commit as identity")
            print(proc.stdout)
            return 1

    omit_audit = FIXTURES / "omit-0050" / "audit.json"
    omit_plan = FIXTURES / "omit-0050" / "plan.json"
    proc = _run(omit_audit, omit_plan)
    if proc.returncode == 0 or "RESULT:NOT_MET" not in (proc.stdout or ""):
        print("ASSERT:FAIL omit-0050 must NOT_MET")
        print(proc.stdout)
        print(proc.stderr)
        return 1
    if UNBOUND_NEEDLE not in (proc.stdout or ""):
        print("ASSERT:FAIL omit-0050 must refuse derived unbound ADR 0050")
        print(proc.stdout)
        return 1

    ok_audit = FIXTURES / "content-identity" / "audit.json"
    ok_plan = FIXTURES / "content-identity" / "plan.json"
    proc = _run(ok_audit, ok_plan)
    if proc.returncode != 0 or "RESULT:MET" not in (proc.stdout or ""):
        print("ASSERT:FAIL content-identity must MET")
        print(proc.stdout)
        print(proc.stderr)
        return 1

    print("ASSERT:PASS X2 refuses commit-as-name and omitted 0050; content identity MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
