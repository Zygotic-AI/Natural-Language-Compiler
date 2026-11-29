"""Git semver tags for hub release (shipped baseline). Not integrity/nlc-version.json."""

from __future__ import annotations

# nlc:decision-point=last-release-comparison-base

import re
import subprocess
from pathlib import Path

from nouns.release_probe.release_probe import (  # noqa: E402
    ProbeFailure,
    confirmed_exists,
    confirmed_text,
    run_argv,
)

BOUNDARY = "bba-emit"
_HARDCODED_BASE = re.compile(
    r"origin/release/v0\.[34]|refs/remotes/origin/release/v0\.[34]|DEFAULT_BASE_REFS"
)
_MERGE_BASE_CALL = re.compile(r"merge-base")
_SHARED_NAME = "last_release_merge_base"

HUB_ROOT = Path(__file__).resolve().parents[3]


def _git(
    *args: str,
    root: Path | None = None,
    runner: object | None = None,
) -> subprocess.CompletedProcess[str]:
    return run_argv(["git", *args], cwd=root or HUB_ROOT, runner=runner)


def list_version_tags(root: Path | None = None, runner: object | None = None) -> list[str]:
    proc = _git("tag", "-l", "v*.*.*", "--sort=-version:refname", root=root, runner=runner)
    confirmed_text(proc, empty_ok=True)
    return [t.strip() for t in (proc.stdout or "").splitlines() if t.strip()]


def tag_exists(tag: str, root: Path | None = None, runner: object | None = None) -> bool:
    proc = _git("rev-parse", "-q", "--verify", f"{tag}^{{commit}}", root=root, runner=runner)
    return confirmed_exists(proc, require_stdout=True)


def tag_commit(tag: str, root: Path | None = None, runner: object | None = None) -> str:
    proc = _git("rev-parse", "-q", "--verify", f"{tag}^{{commit}}", root=root, runner=runner)
    if not confirmed_exists(proc, require_stdout=True):
        return ""
    return (proc.stdout or "").strip()


def remote_tag_commit_only(
    tag: str, remote: str = "origin", root: Path | None = None, runner: object | None = None
) -> str:
    """Peeled commit for refs/tags/{tag} on remote (annotated tag object id is not the commit)."""
    peeled = _git("ls-remote", remote, f"refs/tags/{tag}^{{}}", root=root, runner=runner)
    confirmed_text(peeled, empty_ok=True)
    if peeled.stdout.strip():
        parts = peeled.stdout.strip().splitlines()[0].split()
        if parts:
            return parts[0]
    proc = _git("ls-remote", remote, f"refs/tags/{tag}", root=root, runner=runner)
    confirmed_text(proc, empty_ok=True)
    if proc.stdout.strip():
        parts = proc.stdout.strip().splitlines()[0].split()
        if parts:
            return parts[0]
    return ""


def remote_tag_commit(
    tag: str, remote: str = "origin", root: Path | None = None, runner: object | None = None
) -> str:
    """Remote shipped tag commit when resolvable, else local peeled tag."""
    remote_at = remote_tag_commit_only(tag, remote, root, runner=runner)
    if remote_at:
        return remote_at
    return tag_commit(tag, root, runner=runner)


def canonical_tag_commit(tag: str, remote: str = "origin", root: Path | None = None) -> str:
    """SSOT shipped baseline commit for reset/verify (prefer remote tag object)."""
    return remote_tag_commit(tag, remote, root)


def local_remote_tag_divergence(
    tag: str, remote: str = "origin", root: Path | None = None, runner: object | None = None
) -> tuple[str, str] | None:
    """(local_commit, remote_commit) when both exist and differ."""
    local = tag_commit(tag, root, runner=runner)
    remote_at = remote_tag_commit_only(tag, remote, root, runner=runner)
    if local and remote_at and local != remote_at:
        return local, remote_at
    return None


def align_local_tag_to_remote(
    tag: str, remote: str = "origin", root: Path | None = None, runner: object | None = None
) -> str | None:
    """Replace local tag with the remote tag ref. Does not push. Returns peeled commit or None."""
    diverged = local_remote_tag_divergence(tag, remote, root, runner=runner)
    if not diverged:
        return None
    proc = _git("fetch", remote, f"+refs/tags/{tag}:refs/tags/{tag}", root=root, runner=runner)
    confirmed_text(proc, empty_ok=True)
    peeled = tag_commit(tag, root, runner=runner)
    if not peeled:
        raise ProbeFailure("empty output: aligned tag commit", kind="empty")
    return peeled


def tag_is_ancestor(
    tag: str, ref: str, root: Path | None = None, runner: object | None = None
) -> bool:
    proc = _git("merge-base", "--is-ancestor", tag, ref, root=root, runner=runner)
    return confirmed_exists(proc, require_stdout=False)


def tag_key(tag: str) -> tuple[int, int, int]:
    body = tag.lstrip("v")
    parts = body.split(".")
    if len(parts) != 3:
        return (0, 0, 0)
    try:
        return (int(parts[0]), int(parts[1]), int(parts[2]))
    except ValueError:
        return (0, 0, 0)


def tag_version(tag: str) -> str:
    return tag.lstrip("v")


def reachable_tags(
    to_ref: str = "HEAD", root: Path | None = None, runner: object | None = None
) -> list[str]:
    return [
        t
        for t in list_version_tags(root, runner=runner)
        if tag_exists(t, root, runner=runner) and tag_is_ancestor(t, to_ref, root, runner=runner)
    ]


def last_shipped_tag(to_ref: str = "HEAD", root: Path | None = None) -> str | None:
    tags = reachable_tags(to_ref, root)
    return tags[0] if tags else None


def last_shipped_version(to_ref: str = "HEAD", root: Path | None = None) -> str | None:
    tag = last_shipped_tag(to_ref, root)
    return tag_version(tag) if tag else None


def resolve_shipped_baseline(
    to_ref: str = "HEAD", root: Path | None = None
) -> tuple[str | None, str | None]:
    """Newest reachable tag on ref, else highest semver tag name (rewritten main)."""
    shipped_tag = last_shipped_tag(to_ref, root)
    if shipped_tag:
        return shipped_tag, tag_version(shipped_tag)
    tags = list_version_tags(root)
    if not tags:
        return None, None
    fallback = tags[0]
    if tag_is_ancestor(fallback, to_ref, root):
        return fallback, tag_version(fallback)
    return fallback, tag_version(fallback)


def resolve_shipped_version(to_ref: str = "HEAD", root: Path | None = None) -> str | None:
    _tag, ver = resolve_shipped_baseline(to_ref, root)
    return ver


def previous_shipped_tag(
    before_version: str, to_ref: str = "HEAD", root: Path | None = None
) -> str | None:
    tags = reachable_tags(to_ref, root)
    if not tags:
        return None
    target = f"v{before_version.lstrip('v')}"
    for tag in tags:
        if tag == target:
            continue
        if tag_key(tag) < tag_key(target):
            return tag
    return None


def parse_semver(version: str) -> tuple[int, int, int]:
    parts = version.lstrip("v").split(".")
    return (int(parts[0]), int(parts[1]), int(parts[2]))


def production_main_ref(root: Path | None = None, runner: object | None = None) -> str:
    """Ref for tagged production (ADR 0044): origin/main, else main."""
    here = root or HUB_ROOT
    for ref in ("origin/main", "refs/remotes/origin/main", "main"):
        proc = _git("rev-parse", "-q", "--verify", f"{ref}^{{commit}}", root=here, runner=runner)
        if confirmed_exists(proc, require_stdout=True):
            return ref
    raise ProbeFailure(
        "cannot resolve main for last-release (0044 tagged production)",
        kind="empty",
    )


def last_release_tag(root: Path | None = None, runner: object | None = None) -> str:
    """Newest v*.*.* tag reachable from main, including when HEAD is a release branch."""
    here = root or HUB_ROOT
    main_ref = production_main_ref(here, runner=runner)
    tags = reachable_tags(to_ref=main_ref, root=here, runner=runner)
    if not tags:
        raise ProbeFailure(f"no v*.*.* tag reachable from {main_ref}", kind="empty")
    return tags[0]


def last_release_merge_base(root: Path | None = None, runner: object | None = None) -> str:
    """merge-base(HEAD, last-release tag on main). Fail-closed; no hardcoded fallback."""
    here = root or HUB_ROOT
    tag = last_release_tag(here, runner=runner)
    proc = _git("merge-base", "HEAD", tag, root=here, runner=runner)
    return confirmed_text(proc, empty_ok=False)


def last_release_errors(root: Path) -> list[str]:
    """NOT_MET when last-release cannot resolve, or a tools file hardcodes a comparison base."""
    errors: list[str] = []
    try:
        tag = last_release_tag(root)
        base = last_release_merge_base(root)
        if not tag or not base:
            errors.append("last-release tag or merge-base empty")
    except ProbeFailure as exc:
        errors.append(f"last-release unresolved: {exc}")
    tools = root / "tools"
    if not tools.is_dir():
        return errors
    skip = {"release_tags.py"}
    for path in tools.rglob("*.py"):
        if path.name in skip or "__pycache__" in path.parts:
            continue
        if path.name.startswith("assert-") or any(
            part.startswith("assert_") for part in path.parts
        ):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if not _MERGE_BASE_CALL.search(text):
            continue
        if _HARDCODED_BASE.search(text) and _SHARED_NAME not in text:
            rel = path.relative_to(root).as_posix()
            errors.append(f"{rel}: merge-base comparison must call last_release_merge_base")
    return errors
