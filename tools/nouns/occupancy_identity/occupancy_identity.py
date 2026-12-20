"""One occupancy-stable file-walk tree identity (ADR 0110)."""

from __future__ import annotations

BOUNDARY = "bba-emit"

# nlc:rule=NLC-0110-01

import hashlib
import subprocess
from pathlib import Path


def occupancy_stable_file_walk_hash(
    root: Path, extra_exclude: set[str] | frozenset[str] | None = None
) -> str:
    """SHA-256 of tracked path+bytes, always omitting occupancy armor (ADR 0110).

    Extra excludes are cycle-break paths (hash file, evidence, manifest), not a
    second walk. Occupancy paths come only from armor_occupancy_paths().
    """
    from nouns.gate_set.gate_set import armor_occupancy_paths

    skip = set(armor_occupancy_paths())
    if extra_exclude:
        skip |= set(extra_exclude)
    proc = subprocess.run(
        ["git", "ls-files"],
        cwd=str(root),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return ""
    digest = hashlib.sha256()
    for rel in sorted(line.strip() for line in (proc.stdout or "").splitlines() if line.strip()):
        if rel in skip:
            continue
        path = root / rel
        if not path.is_file():
            continue
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
    return digest.hexdigest()
