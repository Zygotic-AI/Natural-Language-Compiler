"""Known-bad: independent rglob tree hash (does not call the occupancy identity)."""

from __future__ import annotations

import hashlib
from pathlib import Path


def parallel_tree_hash(root: Path) -> str:
    digest = hashlib.sha256()
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
    return digest.hexdigest()
