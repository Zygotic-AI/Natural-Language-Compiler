# RCA: occupancy landmine treated hub digest as the whole occupancy set

**Date:** 2026-12-20
**Queue id:** RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN
**Status:** closed (record + packet; preventive already on `4b73059`)
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** what would have prevented this fail — `./release main` after a valid checker-digest sign, `0061.7` / `fitness-planit-identity-evidence`.

---

## 1. Error condition

**Observed.** Commit `a931bf5` (`release: sign v0.10.0`) changed only `integrity/checker-digest.sha256.approval.asc`. `./release main` then printed `RELEASE:REFUSED` / `0061.7 gates: release profile FAIL (CI:FAIL fitness-planit-identity-evidence)`.

**Observed.** `.nlc/planit-change-evidence.json` still recorded `source_tree_sha256` `cec4061dff8214f3607584abae5877b3a619ef0feb3d0c2828bc43343e326d75` from the prior validate (`b733013`). On the signed tree, `source_tree_hash` (hash every worktree file except the evidence file) computed `bd7165835cdfe774d110dba17c86115e3e5441f8d3515c2e341f74b84136037a`. `git status --porcelain` was empty. The only path whose bytes moved between `b733013` and `a931bf5` was occupancy armor.

**Observed (reproduction, `git archive` of those commits).** Hashing the same tree **except** occupancy paths yields `fa182b0a12bd01ad9388396b1591ff5cec5fd72433f0d321ded68caa3022c3b9` at both `b733013` and `a931bf5`. Occupancy skip keeps the Planit fingerprint stable across sign. Including occupancy does not.

**Not inferred.** The owner sign was valid. Gate-set occupancy already excluded that armor (`3317e6e`). The fail is a third fingerprint (`source_tree_hash`) that still hashed occupancy.

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| `./release main` REFUSED `0061.7` `CI:FAIL fitness-planit-identity-evidence` | recorded `source_tree_sha256` != `source_tree_hash` after sign wrote occupancy armor |
| recorded `source_tree_sha256` != `source_tree_hash` after sign wrote occupancy armor | `source_tree_hash` hashes occupancy armor |
| `source_tree_hash` hashes occupancy armor | occupancy landmine completeness = hub digest + `derive_gate_set_paths` only |

**Stop test.** The one thing changes **occupancy landmine completeness = hub digest + `derive_gate_set_paths` only**. That process is not an output of another process we control, because it is the coded gate that occupancy is complete; one more climb is “who forgot Planit hash,” which names an agent, which ADR 0025 forbids.

---

## 3. Impact / scope

Hub `./release main` / `./release tag` only. A valid `./release sign` could not proceed to merge `release/v*` into `main`. Adopter `Released-by:` is unchanged.

---

## 4. Timeline

- `3317e6e` excluded checker-digest armor from gate-set occupancy and hub digest so sign would not remanifest.
- `b733013` `./release validate` recorded Planit `source_tree_sha256` `cec4061d…` **including** occupancy armor.
- Owner signed; `a931bf5` wrote new armor bytes only.
- `./release main` refused `0061.7` / `fitness-planit-identity-evidence` (`cec4061d…` vs `bd716583…`).
- Operator: what caused the Planit hash to need to be skipped; `/rca` what would have prevented this fail.
- `4b73059` skipped occupancy in `source_tree_hash` and required that skip in the occupancy landmine; `38cf677` re-recorded evidence.

---

## 5. Mechanism on reproduction

**Confirmed.** `git archive a931bf5` vs `b733013`:

- Include occupancy (the function at `a931bf5`): `cec4061d…` → `bd716583…` (the fail).
- Skip occupancy: `fa182b0a…` at both commits.
- Occupancy landmine at `a931bf5` asserted hub digest and `derive_gate_set_paths` unchanged after placeholder armor. It did **not** read `source_tree_hash`. That produce could merge.

---

## 6. The one thing

**Occupancy completeness must fail when Planit `source_tree_hash` moves.** The landmine `assert-gate-set-manifest-placeholder-sidecar-fails` treated occupancy as complete when hub digest and `derive_gate_set_paths` did not move. That is one change to that landmine: also require `source_tree_hash` unchanged when occupancy armor is placed. It is not “skip occupancy in `source_tree_hash`” as the root — that skip is the instance patch the landmine would have forced.

---

## 7. Prevention test

If **occupancy landmine completeness = hub digest + `derive_gate_set_paths` only** had also required `source_tree_hash` unchanged when occupancy armor is placed **before** the failure, **`./release main` REFUSED `0061.7` `CI:FAIL fitness-planit-identity-evidence`** could not have occurred because `3317e6e` (occupancy without a Planit skip) would have failed `assert-gate-set-manifest-placeholder-sidecar-fails` before validate recorded a hash that sign then stale.

---

## 8. Contributing factors

- `source_tree_hash` used worktree `rglob` and skipped only `.nlc/planit-change-evidence.json`.
- Re-recording evidence after sign would have papered this instance and still left the next occupancy path able to stale Planit identity.
- Skipping `0061.7` on `main`/`tag` would tag a tree `ci_fitness` fails.

---

## 9. Preventive action

One item: occupancy landmine must fail if placeholder occupancy changes `source_tree_hash`. Already on `4b73059` (`tools/nouns/assert_gate_set_manifest_placeholder_sidecar_fails/assert_gate_set_manifest_placeholder_sidecar_fails.py` plus `source_tree_hash` skip). Tracked: `TODO` row RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN.

**Verification:** `python3 tools/assert-gate-set-manifest-placeholder-sidecar-fails.py` → `ASSERT:PASS`; `python3 tools/fitness-planit-identity-evidence.py` → `RESULT:MET` on current `HEAD`. Inner fail of `./release main` at `a931bf5` was that evidence check.

---

## 10. Follow-up

None required for prevention. `./release main` / `./release tag` still wait on a new checker-digest clearsign of the tree after `38cf677` (Tree moved when occupancy skip was recorded). That is sign intake, not this class.
