"""List ADRs that need a signature from the ADR file and its sidecar only (issue #184)."""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

from typing import NamedTuple
from pathlib import Path

BUCKET_ACCEPTED = "Accepted"
BUCKET_PROPOSED = "Proposed"
_LISTED_STATUS = frozenset({BUCKET_ACCEPTED, BUCKET_PROPOSED})


class NeedRow(NamedTuple):
    """One ADR on the need-signature list."""

    rel: str
    bucket: str
    reason: str


def _reason_from_errors(errors: list[str]) -> str:
    joined = " ".join(errors)
    if "Content-SHA256 mismatch" in joined:
        return "Content-SHA256 mismatch"
    if any(
        token in joined
        for token in ("GOODSIG", "VALIDSIG", "gpg decrypt", "gpg status", "clearsign")
    ):
        return "clearsignature does not verify"
    if "missing sidecar" in joined:
        return "missing sidecar"
    return errors[0]


def _sidecar_present(root: Path, rel: str) -> bool:
    from nouns.owner_sidecar.owner_sidecar import sidecar_path_for_document

    canonical = root / sidecar_path_for_document(rel)
    legacy = root / (rel + ".approval.asc")
    return canonical.is_file() or legacy.is_file()


def adr_need_signature_rows(root: Path) -> list[NeedRow]:
    """Return every numbered current ADR whose sidecar is missing, hash-mismatched, or unverified.

    Reads only `adrs/NNNN-*.md` and the `.approval.asc` beside it. Proposed ADRs
    are a separate labeled bucket (A1: include them on the need-signature list).
    """
    import sys

    sys.path.insert(0, str(root / "tools"))
    from nouns.document_header.document_header import header_fields
    from nouns.owner_sidecar.owner_sidecar import verify_sidecar_p1

    adrs = root / "adrs"
    if not adrs.is_dir():
        return []
    rows: list[NeedRow] = []
    for path in sorted(adrs.glob("[0-9][0-9][0-9][0-9]-*.md")):
        status = header_fields(path.read_text(encoding="utf-8")).get("Status", "")
        if status not in _LISTED_STATUS:
            continue
        rel = path.relative_to(root).as_posix()
        if not _sidecar_present(root, rel):
            rows.append(NeedRow(rel=rel, bucket=status, reason="missing sidecar"))
            continue
        errors = verify_sidecar_p1(root, rel)
        if errors:
            rows.append(NeedRow(rel=rel, bucket=status, reason=_reason_from_errors(errors)))
    return rows


def format_report(rows: list[NeedRow]) -> str:
    """Stable two-bucket report. Same rows → same text."""
    accepted = [row for row in rows if row.bucket == BUCKET_ACCEPTED]
    proposed = [row for row in rows if row.bucket == BUCKET_PROPOSED]
    lines = ["ACCEPTED"]
    if accepted:
        lines.extend(f"{row.rel}  {row.reason}" for row in accepted)
    else:
        lines.append("(none)")
    lines.append("PROPOSED")
    if proposed:
        lines.extend(f"{row.rel}  {row.reason}" for row in proposed)
    else:
        lines.append("(none)")
    return "\n".join(lines) + "\n"


def main() -> int:
    """Print the need-signature list for the current tree. Does not write sidecars."""
    import sys

    root = Path.cwd()
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        root = Path(sys.argv[1]).resolve()
    sys.stdout.write(format_report(adr_need_signature_rows(root)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
