# RCA: occupancy completeness is a named fingerprint list

**Date:** 2026-12-20
**Queue id:** RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN
**Status:** closed (preventive implemented on occupancy-identity-v010: one occupancy-stable tree identity; second independent tree hash is refuse).
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** what would have prevented this fail; then: the first one thing looks like (a) calculate (b) catch that the calc was wrong (c) recalc the one thing (d) do (a) again so (b) works — if that loop exists, the right fix; if not, defend.

---

## 1. Error condition

**Observed.** Commit `a931bf5` (`release: sign v0.10.0`) changed only `integrity/checker-digest.sha256.approval.asc`. `./release main` then printed `RELEASE:REFUSED` / `0061.7 gates: release profile FAIL (CI:FAIL fitness-planit-identity-evidence)`.

**Observed.** Recorded Planit `source_tree_sha256` `cec4061d…` (validate `b733013`) vs `source_tree_hash` `bd716583…` on the signed tree. Porcelain empty. Occupancy skip of the same trees is `fa182b0a…` at both commits.

**Observed (this class already named).** [`docs/rca/2026-10-25-signed-whole-tree-digest.md`](2026-10-25-signed-whole-tree-digest.md) §8 listed `source_tree_hash` as a second whole-tree digest beside hub `content_digest_excluding`. Occupancy / cycle-break bound only the hub digest and gate-set derive.

**Observed (the loop).** Occupancy skip was applied to hub digest, then to gate-set derive (`3317e6e`, so `./release main` would not fail `0061.6`), then to Planit `source_tree_hash` (`4b73059`, so it would not fail `0061.7`). The first RCA one thing was: add Planit to the occupancy landmine’s named fingerprint list. That is (c) recalc, not a closed occupancy law.

**Not inferred.** The owner sign was valid.

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| `./release main` REFUSED `0061.7` `CI:FAIL fitness-planit-identity-evidence` | `source_tree_hash` moved after occupancy write |
| `source_tree_hash` moved after occupancy write | Planit identity uses a second tree-hash primitive that does not skip occupancy |
| Planit identity uses a second tree-hash primitive that does not skip occupancy | occupancy completeness as a named fingerprint list |

**Stop test.** The one thing changes **occupancy completeness as a named fingerprint list**. That process is not an output of another process we control, because it is the occupancy law: which fingerprints must be stable across sign. One more climb is “who forgot Planit,” which names an agent (ADR 0025 forbids). Adding Planit to the landmine list fails this test: that landmine is an output of the named-list law, and it is the next (c).

---

## 3. Impact / scope

Hub `./release sign` → `./release main`. A valid sign can still fail main whenever a new tree fingerprint hashes occupancy. Adopter `Released-by:` is unchanged.

---

## 4. Timeline

- 2026-10-25 RCA enumerated hub digest and Planit `source_tree_hash` as parallel whole-tree digests; occupancy bound hub digest / closure.
- `3317e6e` excluded checker-digest armor from gate-set occupancy so sign would not remanifest (`0061.6`).
- `b733013` validate recorded Planit hash **including** occupancy.
- `a931bf5` sign; `./release main` refused `0061.7`.
- `4b73059` skipped occupancy in `source_tree_hash` and added that name to the occupancy landmine.
- First RCA one thing: landmine must include Planit hash. Operator: that is the (a)(b)(c)(d) loop.

---

## 5. Mechanism on reproduction

**Confirmed.** Independent tree fingerprints already in tree:

- hub `content_digest_excluding` (`git ls-files` + occupancy exclude)
- gate-set `derive_gate_set_paths` / occupancy exclude
- Sign this `tree_without_armor` (git write-tree minus checker-digest armor)
- Planit `source_tree_hash` (worktree `rglob`; occupancy skip only after `4b73059`)
- `worktree_tree_hash` (tracked + untracked; not occupancy-bound)

Each time a post-sign gate (`0061.6`, then `0061.7`) reads a fingerprint that is not on the occupancy list, sign writes armor, that gate fails, occupancy skip is copied onto that fingerprint, the landmine list grows, validate records again, sign works. That is (a) calculate skip for the names we remember (b) catch (c) recalc skip (d) calculate again.

The first RCA one thing is step (c) for Planit. It does not close the set of fingerprints.

---

## 6. The one thing

**Occupancy completeness is not a named fingerprint list.** Retire that law. There is **one occupancy-stable tree identity**. Every post-sign gate that fingerprints the tree calls it. A second independent tree hash is refuse (scan / landmine of a parallel `rglob`/`ls-files` hasher), not a new row on the occupancy landmine.

`source_tree_hash` either is that identity or is deleted in favor of it. Copying `armor_occupancy_paths()` into Planit and listing Planit on the landmine is the instance bandage (`4b73059`), not this one thing.

---

## 7. Prevention test

If **occupancy completeness as a named fingerprint list** had been replaced by **one occupancy-stable tree identity** (a second independent tree hash refused) **before** the failure, **`./release main` REFUSED `0061.7`** could not have occurred because Planit evidence could not have been a parallel `rglob` hasher; it would have used the occupancy-stable identity, so sign could not stale `source_tree_sha256`.

---

## 8. Contributing factors

- `4b73059` stop-gap: skip occupancy in `source_tree_hash` and assert that name on the landmine. Leaves the next hasher able to fail the next `0061.*`.
- Skipping `0061.7` on `main`/`tag` would tag a tree `ci_fitness` fails.
- Re-recording evidence after sign papers one instance.

---

## 9. Preventive action

One item: one occupancy-stable tree identity; refuse a second independent tree hash. Implemented: `occupancy_stable_file_walk_hash`; `source_tree_hash` and `content_digest_excluding` call it; `assert-second-tree-hash-fails` refuses a parallel hasher; occupancy landmine is identity unchanged under placeholder. Tracked: `TODO` row RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN preventive.

**Verification after implement:** a new worktree `rglob`+sha256 tree fingerprint that does not call the identity cannot merge. Placing occupancy armor must not change that identity. `./release sign` then `./release main` must not require a skip-list edit.

---

## 10. Follow-up

The instance skip on `4b73059` may stay until the identity exists so this tag can proceed. That bandage is not the preventive.
