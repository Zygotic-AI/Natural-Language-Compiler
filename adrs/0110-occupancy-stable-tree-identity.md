# ADR 0110 — Occupancy-stable tree identity

- Status: Accepted
- Date: 2026-12-20
- Revision: 1
- Deciders: Human manager
- Class: F (integrity / hub produce)
- Corpus: nlc
- Decision-point: occupancy-stable-tree-identity
- Related: [ADR 0050](0050-evidence-identity-content-not-history.md), [ADR 0055](0055-staged-activation-of-gate-machinery.md), [ADR 0057](0057-tag-time-checker-digest.md), [ADR 0061](0061-release-in-seven-steps.md)
- Version class of this change: **patch** on in-flight v0.10.0 (occupancy law; not a published-contract break)
- Amends: [ADR 0057](0057-tag-time-checker-digest.md) (occupancy completeness)

## Context

Owner armor occupies known paths so `./release sign` does not remanifest. Occupancy completeness was a named fingerprint list: hub digest, then gate-set derive, then Planit `source_tree_hash`. Each post-sign gate that invented a file-walk hash failed `./release main` until that name was added to the skip list. RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN: that list is the loop.

## Decision

1. **One occupancy-stable file-walk identity.** `occupancy_stable_file_walk_hash` hashes tracked path+bytes and always omits `armor_occupancy_paths()`. Occupancy paths are added only there.
2. **Callers.** Hub `content_digest_excluding` and Planit `source_tree_hash` call that identity. Extra cycle-break excludes (hash file, evidence, manifest) are arguments to the same function, not a second walk.
3. **Second file-walk is refuse.** A parallel `rglob` or `git ls-files` sha256 walk of the tree that does not call the identity cannot merge. Gate: `assert-second-tree-hash-fails`.
4. **Git write-tree fingerprints** (Sign this `Tree`, `worktree_tree_hash`) keep git object ids. They strip `armor_occupancy_paths()`. They are not a second file-walk hasher. Tags signed before this ADR used checker-digest-armor-only strip; `previous_tag` still accepts that Tree on those commits. New Sign this uses occupancy strip.
5. **Named fingerprint-list completeness is retired.** The occupancy landmine requires the identity unchanged under placeholder armor, and derive membership unchanged. It does not grow a list of named hashes.

## CONTROL-LIFECYCLE

| Phase | Walkthrough |
| ----- | ----------- |
| Create | Identity function exists. Occupancy paths stay `armor_occupancy_paths()`. Post-sign file-walk gates call it. |
| Change | New occupancy path is added only to `armor_occupancy_paths()`. Identity omits it. New file-walk hasher that does not call the identity is refuse. |
| Sign | `./release sign` writes occupancy. Identity must not move. Checker-digest Sign this last after remanifest. |
| Ingest | `./release main` `0061.7` reads fingerprints that call the identity. |
| Rotate | Occupancy path add. Identity body change is a verifier change: staging + activate when the path is self-ref. |
| First bootstrap | Existing occupancy paths. No new bootstrap signature. |
| Known-bad | Legitimate verifier change through staging: `assert-verifier-change-via-staging-passes` ASSERT:PASS. Parallel file-walk hasher: `assert-second-tree-hash-fails` ASSERT:FAIL on the specimen. |

## Gate

| Criterion | Blocking? | Pass when |
| --------- | --------- | --------- |
| Identity exists | yes | `occupancy_stable_file_walk_hash` in `tools/nouns/occupancy_identity/` |
| Callers | yes | `source_tree_hash` and `content_digest_excluding` call it |
| Occupancy landmine | yes | Placeholder armor does not change the identity |
| Second hasher | yes | `python3 tools/assert-second-tree-hash-fails.py` ASSERT:PASS |
| Staging known-bad | yes | `python3 tools/assert-verifier-change-via-staging-passes.py` ASSERT:PASS |

## Consequences

- `./release sign` then `./release main` does not require a skip-list edit.
- Planit evidence uses `git ls-files` (same inventory as hub digest), not worktree `rglob`.
- Sign this `Tree` remains a git tree id with occupancy stripped. `previous_tag` still verifies tags whose signed Tree used the pre-0110 checker-digest-only strip.

## Rejected

- Adding Planit `source_tree_hash` as another named row on the occupancy landmine (the skip-list loop).
- Collapsing Sign this `Tree` into sha256.
- Skipping `0061.7` on `./release main`.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Nouns / verbs / goals touched:** occupancy identity; Planit evidence; hub content digest; `./release` Tree.
- **Adjectives that must hold:** occupancy write does not move the identity; a second file-walk hasher is ASSERT:FAIL.
- **Non-goals:** new minor v0.11.0; skipping `0061.7`.
- **Tests:** `assert-gate-set-manifest-placeholder-sidecar-fails`; `assert-second-tree-hash-fails`; `assert-verifier-change-via-staging-passes`; `fitness-planit-identity`.
- **Impact:** `./release sign` then `main` on v0.10.0.
