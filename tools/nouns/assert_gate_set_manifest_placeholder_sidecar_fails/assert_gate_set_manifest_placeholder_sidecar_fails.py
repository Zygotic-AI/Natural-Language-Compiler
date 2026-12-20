"""Landmine: placeholder armor must not change occupancy-stable identity or derive.

ADR 0110: completeness is the identity, not a named fingerprint list.
"""

from __future__ import annotations

BOUNDARY = "bba-emit"

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))

from nouns.gate_set.gate_set import (  # noqa: E402
    armor_occupancy_paths,
    derive_gate_set_paths,
    place_placeholder_armor,
    reset_cache_for_tests,
)
from nouns.gate_set_manifest.gate_set_manifest import (  # noqa: E402
    MANIFEST_REL,
    _manifest_path_set,
)
from nouns.occupancy_identity.occupancy_identity import occupancy_stable_file_walk_hash  # noqa: E402


def _manifest_path_column(root: Path) -> list[str]:
    manifest = root / MANIFEST_REL
    return sorted(_manifest_path_set(manifest.read_bytes()))


def main() -> int:
    occupancy = list(armor_occupancy_paths())
    if not occupancy:
        print("ASSERT:FAIL armor_occupancy_paths is empty")
        return 1
    baseline_paths = _manifest_path_column(ROOT)
    with tempfile.TemporaryDirectory() as td:
        tree = Path(td) / "tree"
        subprocess.run(
            ["git", "clone", "--local", str(ROOT), str(tree)],
            check=True,
            capture_output=True,
        )
        subprocess.run(
            [
                "bash",
                "-c",
                f"cd {ROOT} && tar cf - --exclude=.git . | (cd {tree} && tar xf -)",
            ],
            check=True,
        )
        added = subprocess.run(
            ["git", "diff", "--cached", "--name-only", "-z", "--diff-filter=A"],
            cwd=ROOT,
            capture_output=True,
            check=True,
        )
        names = [n for n in added.stdout.decode().split("\0") if n]
        if names:
            subprocess.run(["git", "add", "--", *names], cwd=tree, check=True)
        saved_cache = os.environ.pop("NLC_GATE_SET_CACHE", None)
        reset_cache_for_tests()
        before_derive = derive_gate_set_paths(tree)
        before_identity = occupancy_stable_file_walk_hash(tree)
        placed = place_placeholder_armor(tree)
        if sorted(placed) != sorted(occupancy):
            print(f"ASSERT:FAIL occupancy {occupancy!r} != placed {placed!r}")
            return 1
        for rel in placed:
            subprocess.run(["git", "add", rel], cwd=tree, check=True)

        reset_cache_for_tests()
        after_derive = derive_gate_set_paths(tree)
        if saved_cache is not None:
            os.environ["NLC_GATE_SET_CACHE"] = saved_cache
        reset_cache_for_tests()
        if after_derive != before_derive:
            print(
                "ASSERT:FAIL placeholder occupancy changed derive_gate_set_paths "
                f"(was {len(before_derive)}, now {len(after_derive)})"
            )
            return 1
        if _manifest_path_column(tree) != baseline_paths:
            print("ASSERT:FAIL placeholder occupancy changed manifest path column")
            return 1
        after_identity = occupancy_stable_file_walk_hash(tree)
        if after_identity != before_identity:
            print(
                "ASSERT:FAIL placeholder occupancy changed occupancy-stable identity "
                f"({before_identity} -> {after_identity})"
            )
            return 1

    print("ASSERT:PASS placeholder occupancy does not change occupancy-stable identity")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
