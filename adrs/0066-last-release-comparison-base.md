# ADR 0066 — Last-release comparison base

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: F (process / hub produce)
- Corpus: nlc
- Decision-point: last-release-comparison-base
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Hub tools compared `HEAD` to leftover clones (`origin/release/v0.4.0`, `v0.3.0`). Those names are not the last production release. ADR 0044 says `main` is tagged production.

## Decision

1. **Last release** is the newest `v*.*.*` tag reachable from `main` (tagged production). The same tag is the comparison base when the tool runs on a `release/v*` branch or any other branch.
2. **One function.** `last_release_tag` and `last_release_merge_base` in `tools/nouns/release_tags/release_tags.py` are the only comparison-base implementation. Callers do not pass a hardcoded release-line ref.
3. **Fail closed.** If `main` or that tag cannot be resolved, the check is NOT_MET. Falling back to `HEAD` or a leftover `release/v*` is a defect.

## Lifecycle walkthrough (create, change, sign, ingest, rotate, first bootstrap)

### Create
Add `last_release_merge_base` and switch callers in the same change. The live overlap and last-release fitness refuse a leftover hardcoded base (known-bad `tools/assert-last-release-hardcoded-base-fails.py`).

### Change
Edit `release_tags.py`. Callers keep importing the same names. A second comparison-base helper is a defect (ADR 0063).

### Sign
Owner signs this ADR in the signing batch. No per-tool signature (ADR 0055 / 0061).

### Ingest
`tools/fitness-last-release.py` and `tools/fitness-adr-decision-point-register.py` load on the next gate run.

### Rotate
Not a key. Changing the definition of last-release is a new revision of this ADR.

### First bootstrap
This landing is the first bootstrap: no prior last-release function existed.

## Consequences

- `hub_own_produce`, `mandated_paths`, live-self-ref, and owner-key trust call the shared function.
- Known-bad: a tools file that `git merge-base HEAD origin/release/v0.4.0` without `last_release_merge_base`.

## Rejected

- Keeping `v0.3.0` as an immutable first-production fallback.
- A second last-release helper per noun.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Tests:** `tools/fitness-last-release.py`; `tools/assert-last-release-hardcoded-base-fails.py`.
- **Impact:** one comparison base for hub produce diffs.
