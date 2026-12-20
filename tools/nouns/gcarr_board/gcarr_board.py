"""Gate GCARR board (ADR 0108)."""

from __future__ import annotations

# nlc:decision-point=interview-working-set-gcarr-goals

BOUNDARY = "bba-emit"

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_ROOT_NAMES = {
    "invoice-correct",
    "changed-only-ok",
    "retrying-nested-ok",
}
ID_RX = re.compile(r"^(G|C|A|R|Rec)[0-9]+$")
KINDS = {"G", "C", "A", "R", "Rec"}
STATES = {"open", "resolved", "withdrawn"}


def skip_specimen(root: Path) -> bool:
    return root.name in SKIP_ROOT_NAMES


def board_errors(data: object, *, rel: str) -> list[str]:
    if not isinstance(data, dict):
        return [f"{rel}: board must be an object"]
    errors: list[str] = []
    if not str(data.get("run_id") or "").strip():
        errors.append(f"{rel}: run_id required")
    items = data.get("items")
    if not isinstance(items, list):
        errors.append(f"{rel}: items must be an array")
        return errors
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"{rel}[{i}]: item must be an object")
            continue
        ident = str(item.get("id") or "")
        kind = str(item.get("kind") or "")
        state = str(item.get("state") or "")
        if not ID_RX.match(ident):
            errors.append(f"{rel}[{i}]: id must match G|C|A|R|Rec + number")
        if kind not in KINDS:
            errors.append(f"{rel}[{i}]: kind must be G|C|A|R|Rec")
        if ident and kind and not ident.startswith(kind):
            errors.append(f"{rel}[{i}]: id prefix must match kind (no G/C steal)")
        if state not in STATES:
            errors.append(f"{rel}[{i}]: state must be open|resolved|withdrawn (not closed)")
        if not str(item.get("text") or "").strip():
            errors.append(f"{rel}[{i}]: text required")
        if kind == "Rec" and item.get("from") in KINDS - {"Rec"}:
            errors.append(f"{rel}[{i}]: Rec must not arise from G/C/A/R")
    return errors


def open_items(data: dict) -> list[str]:
    found: list[str] = []
    for item in data.get("items") or []:
        if isinstance(item, dict) and item.get("state") == "open":
            found.append(str(item.get("id")))
    return found


def collect_errors(root: Path) -> list[str]:
    errors: list[str] = []
    interview = root / ".nlc" / "interview"
    packet_path = root / ".nlc" / "interview-packet.json"
    bind_ready = False
    if packet_path.is_file():
        try:
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            packet = {}
        bind_ready = packet.get("bind_ready") is True
    if not interview.is_dir():
        return errors
    for path in sorted(interview.rglob("gcarr-board.json")):
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid json {exc}")
            continue
        errors.extend(board_errors(data, rel=rel))
        if bind_ready and isinstance(data, dict) and open_items(data):
            errors.append(f"{rel}: open GCARR items while bind_ready is true")
    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]).resolve() if args else ROOT
    if skip_specimen(root):
        print("RESULT:MET skip (invoice-correct specimen)")
        return 0
    errors = collect_errors(root)
    if errors:
        for item in errors:
            print(f"VIOLATION {item}")
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
