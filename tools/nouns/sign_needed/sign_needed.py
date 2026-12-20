"""Owner-invoked: sign every document that should have a sidecar and currently does not verify.

C8: agents never mint armor. This module is the owner running gpg with the pinned
secret key (ADR 0052). CI has no secret key and must refuse.
"""

from __future__ import annotations

# nlc:decision-point=owner-openpgp-sidecar-format

BOUNDARY = "bba-emit"

import datetime
import re
import subprocess
import sys
from pathlib import Path

from nouns.gate_set_manifest.gate_set_manifest import MANIFEST_REL
from nouns.owner_sidecar.owner_sidecar import (
    OWNER_KEY_REL,
    REPO_SLUG,
    TRUSTED_REL,
    content_hash,
    load_trusted_fingerprints,
    numbered_adr_rel,
    read_status_line,
    sidecar_path_for_document,
    verify_sidecar_p1,
)
from nouns.fitness_adr_owner_sidecar.fitness_adr_owner_sidecar import accepted_document_rels
from nouns.document_header.document_header import header_fields

_HEADING = re.compile(r"^#\s+(.*)$")
_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
CHECKER_DIGEST_REL = "integrity/checker-digest.sha256"


def pinned_fingerprint(root: Path) -> str:
    """Return the single in-force owner fingerprint, or raise SystemExit."""
    fps, errors = load_trusted_fingerprints(root)
    if errors:
        raise SystemExit("sign-needed: " + "; ".join(errors))
    if len(fps) != 1:
        raise SystemExit(
            f"sign-needed: {TRUSTED_REL} must list exactly one fingerprint (got {len(fps)})"
        )
    return next(iter(fps))


def secret_key_present(fingerprint: str) -> bool:
    """True when gpg has a secret key for the pinned fingerprint."""
    proc = subprocess.run(
        ["gpg", "--batch", "--list-secret-keys", "--with-colons", fingerprint],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return False
    for line in (proc.stdout or "").splitlines():
        parts = line.split(":")
        if parts and parts[0] in {"sec", "ssb"}:
            return True
    return False


def documents_that_should_be_signed(root: Path) -> list[str]:
    """Accepted numbered ADRs, other Accepted non-ADR docs, and the gate-set manifest.

    Proposed ADRs are not in this set (ADR 0057). The release checker-digest is
    `./release sign`, not this script.
    """
    found: list[str] = []
    adrs = root / "adrs"
    if adrs.is_dir():
        for path in sorted(adrs.glob("[0-9][0-9][0-9][0-9]-*.md")):
            status = header_fields(path.read_text(encoding="utf-8")).get("Status", "")
            if status == "Accepted":
                found.append(path.relative_to(root).as_posix())
    for rel in accepted_document_rels(root):
        if numbered_adr_rel(rel):
            continue
        found.append(rel)
    manifest = root / MANIFEST_REL
    if manifest.is_file():
        found.append(MANIFEST_REL)
    unique = []
    seen: set[str] = set()
    for rel in found:
        if rel == CHECKER_DIGEST_REL:
            continue
        if rel in seen:
            continue
        seen.add(rel)
        unique.append(rel)
    return unique


def documents_needing_signature(root: Path) -> list[str]:
    """Subset of documents_that_should_be_signed whose sidecar is missing or does not verify."""
    need: list[str] = []
    for rel in documents_that_should_be_signed(root):
        errors = verify_sidecar_p1(root, rel)
        if errors:
            need.append(rel)
    return need


def _heading(root: Path, rel: str) -> str:
    path = root / rel
    if not path.is_file():
        return rel
    text = path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        match = _HEADING.match(line)
        if match:
            return _LINK.sub(r"\1", match.group(1)).strip()[:180]
        break
    return rel


def statement_plaintext(root: Path, rel: str, *, today: str) -> str:
    """ADR 0052 clearsign body for one document."""
    digest = content_hash((root / rel).read_bytes())
    status = read_status_line(root / rel) or "Accepted"
    summary = f"Ratify {_heading(root, rel)}"
    if rel == MANIFEST_REL:
        summary = "Gate-set baseline manifest."
    return (
        f"Repo: {REPO_SLUG}\n"
        f"Document: {rel}\n"
        f"Content-SHA256: {digest}\n"
        f"Decision: {status}\n"
        f"Date: {today}\n"
        f"Summary: {summary}\n"
    )


def clearsign_statement(fingerprint: str, plaintext: str) -> str:
    """Run gpg --clearsign with the pinned key. Raises SystemExit on failure."""
    proc = subprocess.run(
        ["gpg", "--local-user", fingerprint, "--clearsign"],
        input=plaintext,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0 or "BEGIN PGP SIGNED MESSAGE" not in (proc.stdout or ""):
        err = (proc.stderr or proc.stdout or "gpg --clearsign failed").strip()
        raise SystemExit(f"sign-needed: gpg --clearsign failed: {err}")
    return proc.stdout


def write_sidecar(root: Path, rel: str, armor: str) -> Path:
    """Write the clearsigned armor beside the document. Returns the sidecar path."""
    dest = root / sidecar_path_for_document(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(armor, encoding="utf-8")
    return dest


def sign_one(root: Path, rel: str, fingerprint: str, *, today: str) -> Path:
    """Clearsign one document and write its sidecar. Verifies before returning."""
    armor = clearsign_statement(fingerprint, statement_plaintext(root, rel, today=today))
    dest = write_sidecar(root, rel, armor)
    errors = verify_sidecar_p1(root, rel)
    if errors:
        raise SystemExit(f"sign-needed: wrote {dest.as_posix()} but verify failed: {errors[0]}")
    return dest


def run(root: Path, *, dry_run: bool) -> int:
    """List or sign every document that should be signed and currently does not verify."""
    need = documents_needing_signature(root)
    if not need:
        print("sign-needed: nothing to sign")
        return 0
    for rel in need:
        print(f"NEED {rel}")
    if dry_run:
        print(f"sign-needed: {len(need)} document(s); dry-run, wrote nothing")
        return 0
    fingerprint = pinned_fingerprint(root)
    if not secret_key_present(fingerprint):
        print(
            f"sign-needed: no secret key for {fingerprint}. "
            f"Import the owner private key, or sign on the machine that holds it."
        )
        print(f"Public key in-repo: {OWNER_KEY_REL}")
        return 1
    today = datetime.date.today().isoformat()
    for rel in need:
        dest = sign_one(root, rel, fingerprint, today=today)
        print(f"SIGNED {dest.relative_to(root).as_posix()}")
    print(f"sign-needed: signed {len(need)} document(s)")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI: `python3 tools/sign-needed.py [--dry-run] [tree]`."""
    args = list(sys.argv[1:] if argv is None else argv)
    dry_run = False
    tree = Path.cwd()
    for item in args:
        if item in {"--dry-run", "-n"}:
            dry_run = True
            continue
        if item in {"-h", "--help"}:
            print("Usage: python3 tools/sign-needed.py [--dry-run] [tree]")
            print("Signs Accepted ADR / Accepted-document / gate-set sidecars that do not verify.")
            print("Uses the secret key matching integrity/owner-keys/TRUSTED_FINGERPRINTS.")
            print("Does not sign Proposed ADRs. Does not sign the release checker-digest.")
            return 0
        if item.startswith("-"):
            print(f"sign-needed: unknown flag {item}", file=sys.stderr)
            return 2
        tree = Path(item).resolve()
    return run(tree, dry_run=dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
