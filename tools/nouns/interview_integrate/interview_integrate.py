"""Write interview-packet.json from accepted Goal/Const/DK keep-list ids (ADR 0108)."""

from __future__ import annotations

# nlc:decision-point=interview-working-set-gcarr-goals

BOUNDARY = "bba-emit"

import argparse
import json
import sys
from pathlib import Path

KIND_TO_FIELD = {
    "goal": "goals",
    "requirement": "requirements",
    "knowledge_domain": "knowledge_domains",
}


def load_keep_files(interview_dir: Path) -> list[tuple[Path, dict]]:
    rows: list[tuple[Path, dict]] = []
    for path in sorted(interview_dir.rglob("*.json")):
        if path.name in {"gcarr-board.json", "d-list.json"}:
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            rows.append((path, payload))
    return rows


def integrate(root: Path, interview_id: str, outcome: str) -> dict:
    folder = root / ".nlc" / "interview" / interview_id
    if not folder.is_dir():
        raise FileNotFoundError(folder.as_posix())
    goals: dict[str, str] = {}
    requirements: dict[str, str] = {}
    domains: dict[str, str] = {}
    buckets = {
        "goals": goals,
        "requirements": requirements,
        "knowledge_domains": domains,
    }
    for path, payload in load_keep_files(folder):
        if payload.get("promoted") is not True:
            continue
        field = KIND_TO_FIELD.get(str(payload.get("kind")))
        if field is None:
            continue
        ident = str(payload.get("id") or "")
        body = str(payload.get("body") or payload.get("context") or ident)
        prior = buckets[field].get(ident)
        if prior is not None and prior != body:
            raise ValueError(f"conflict on {ident}: merge fail-closed")
        buckets[field][ident] = body
    packet = {
        "schema": 1,
        "outcome": outcome,
        "goals": [goals[key] for key in sorted(goals)],
        "requirements": [requirements[key] for key in sorted(requirements)],
        "knowledge_domains": [domains[key] for key in sorted(domains)],
        "bind_ready": True,
        "source_interview_id": interview_id,
    }
    if not packet["goals"] or not packet["requirements"] or not packet["knowledge_domains"]:
        raise ValueError("integrate needs at least one promoted Goal, Const, and DK")
    dest = root / ".nlc" / "interview-packet.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
    return packet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Integrate accepted interview ids into the UC1 packet")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--interview", required=True)
    parser.add_argument("--outcome", required=True)
    args = parser.parse_args(argv)
    try:
        packet = integrate(args.root.resolve(), args.interview, args.outcome)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"INTERVIEW_INTEGRATE:NOT_MET {exc}", file=sys.stderr)
        return 1
    print("INTERVIEW_INTEGRATE:MET " + str(len(packet["goals"])) + " goals")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
