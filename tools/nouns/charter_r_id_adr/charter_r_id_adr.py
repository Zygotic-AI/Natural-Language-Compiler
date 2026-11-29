"""ADR 0031: two-way R-id ↔ ratifying ADR. One R-id, one ADR (D.3)."""

from __future__ import annotations

# nlc:decision-point=charter-ratification-program

BOUNDARY = "bba-emit"

import json
import re
import sys
from pathlib import Path

from nouns.document_header.document_header import header_fields

ROOT = Path(__file__).resolve().parents[3]
CHARTER = "CHARTER.md"
BACKLOG = "integrity/charter-ratify-backlog.json"
_RID = re.compile(r"\*\*(R\d+)\.\*\*")
_RATIFIES = re.compile(r"^R\d+$")


def published_r_ids(root: Path) -> list[str]:
    text = (root / CHARTER).read_text(encoding="utf-8")
    return sorted(set(_RID.findall(text)), key=lambda s: int(s[1:]))


def ratifying_adrs(root: Path) -> dict[str, list[str]]:
    mapping: dict[str, list[str]] = {}
    for path in sorted((root / "adrs").glob("[0-9][0-9][0-9][0-9]-*.md")):
        fields = header_fields(path.read_text(encoding="utf-8"))
        raw = fields.get("Ratifies", "").strip()
        if not raw:
            continue
        adr = path.name[:4]
        for part in raw.split(","):
            rid = part.strip()
            if not _RATIFIES.match(rid):
                mapping.setdefault(f"INVALID:{rid}", []).append(adr)
                continue
            mapping.setdefault(rid, []).append(adr)
    return mapping


def r_id_errors(root: Path) -> list[str]:
    published = published_r_ids(root)
    mapping = ratifying_adrs(root)
    errors: list[str] = []
    for rid in published:
        owners = mapping.get(rid) or []
        if len(owners) == 0:
            errors.append(f"{rid} has no ratifying ADR")
        elif len(owners) > 1:
            errors.append(f"{rid} has more than one ratifying ADR: {', '.join(owners)}")
    for rid, owners in sorted(mapping.items()):
        if rid.startswith("INVALID:"):
            errors.append(f"non-R Ratifies value {rid[8:]!r} on ADR {', '.join(owners)}")
            continue
        if rid not in published:
            errors.append(f"{rid} is ratified by {', '.join(owners)} but is not published in CHARTER.md")
        for adr in owners:
            path = next((root / "adrs").glob(f"{adr}-*.md"), None)
            if path is None:
                continue
            fields = header_fields(path.read_text(encoding="utf-8"))
            raw = fields.get("Ratifies", "").strip()
            ids = [p.strip() for p in raw.split(",") if p.strip()]
            if len(ids) != 1:
                errors.append(f"{path.relative_to(root).as_posix()}: Ratifies must be exactly one R-id")
    backlog_path = root / BACKLOG
    if backlog_path.is_file():
        data = json.loads(backlog_path.read_text(encoding="utf-8"))
        for row in data.get("rules") or []:
            if not isinstance(row, dict):
                continue
            rid = str(row.get("id") or "")
            if rid == "R26":
                errors.append("R26 is retired; it must not remain in charter-ratify-backlog.json")
                continue
            if rid not in published and rid.startswith("R"):
                errors.append(f"backlog {rid} is not published in CHARTER.md")
            adr = str(row.get("ratifying_adr") or "")
            owners = mapping.get(rid) or []
            if adr and owners and adr not in owners:
                errors.append(f"backlog {rid} ratifying_adr {adr} does not match ADR header {owners}")
    return errors


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--write"]
    root = Path(args[0]).resolve() if args else ROOT
    errors = r_id_errors(root)
    for item in errors:
        print(f"VIOLATION {item}")
    if errors:
        print("RESULT:NOT_MET")
        return 1
    print("RESULT:MET")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
