"""Gate Goal MD registry (ADR 0108)."""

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
FILENAME = re.compile(
    r"^Goal-(?P<n>[0-9]+)-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)-"
    r"(?P<guid>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})\.md$"
)
STATUSES = {"accepted", "proven", "parked"}


def skip_specimen(root: Path) -> bool:
    return root.name in SKIP_ROOT_NAMES


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    fields: dict[str, str] = {}
    for line in parts[1].splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields


def blocks_execute(fields: dict[str, str]) -> bool:
    raw = fields.get("blocks-execute")
    if raw is None or raw == "":
        return True
    return raw.lower() not in {"false", "off", "0", "no"}


def depends_on(fields: dict[str, str]) -> list[str]:
    raw = fields.get("depends-on", "[]")
    if raw.startswith("["):
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return ["__invalid__"]
        if not isinstance(data, list):
            return ["__invalid__"]
        return [str(item) for item in data]
    if not raw:
        return []
    return [part.strip() for part in raw.split(",") if part.strip()]


def load_goals(root: Path) -> dict[str, dict[str, object]]:
    folder = root / ".nlc" / "goal-registry"
    goals: dict[str, dict[str, object]] = {}
    if not folder.is_dir():
        return goals
    for path in sorted(folder.glob("Goal-*.md")):
        match = FILENAME.match(path.name)
        rel = path.relative_to(root).as_posix()
        if not match:
            goals[rel] = {"error": f"{rel}: filename must be Goal-<n>-<slug>-<guid>.md"}
            continue
        text = path.read_text(encoding="utf-8")
        fields = parse_frontmatter(text)
        guid = fields.get("guid", "")
        record: dict[str, object] = {
            "path": rel,
            "fields": fields,
            "filename": match.groupdict(),
            "guid": guid,
            "status": fields.get("status", ""),
            "blocks_execute": blocks_execute(fields),
            "depends_on": depends_on(fields),
        }
        goals[guid or rel] = record
    return goals


def collect_errors(root: Path) -> list[str]:
    errors: list[str] = []
    goals = load_goals(root)
    by_guid = {key: value for key, value in goals.items() if isinstance(value, dict) and value.get("guid")}
    for key, record in goals.items():
        if "error" in record:
            errors.append(str(record["error"]))
            continue
        rel = str(record["path"])
        fields = record["fields"]
        if not isinstance(fields, dict):
            errors.append(f"{rel}: missing frontmatter")
            continue
        if not fields.get("guid"):
            errors.append(f"{rel}: missing guid")
            continue
        filename = record["filename"]
        if isinstance(filename, dict) and fields.get("guid") != filename.get("guid"):
            errors.append(f"{rel}: guid must match filename")
        if fields.get("status") not in STATUSES:
            errors.append(f"{rel}: status must be accepted|proven|parked")
        deps = record["depends_on"]
        if not isinstance(deps, list) or "__invalid__" in deps:
            errors.append(f"{rel}: depends-on must be a JSON array of guids")
            continue
        for dep in deps:
            other = by_guid.get(dep)
            if other is None:
                errors.append(f"{rel}: depends-on {dep} is not a Goal MD guid")
                continue
            if record["blocks_execute"] and other.get("status") != "proven":
                errors.append(
                    f"{rel}: blocks-execute on while {dep} status is {other.get('status')!r} (not proven)"
                )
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
