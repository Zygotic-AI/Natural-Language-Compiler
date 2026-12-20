# Plan: occupancy-stable tree identity on v0.10.0

**Planit:** occupancy-identity-v010
**Outcome:** Do the RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN fix (one occupancy-stable tree identity; a second independent tree hash is refuse) and merge it into `release/v0.10.0` so the v0.10.0 tag includes it.
**Scope (user words):** build a plan to do this rca fix, including merging it into the v0.10.0 release
**Class:** F (integrity / hub produce), same home as ADR 0057
**Tier:** T2, multi-step
**Version:** stays **v0.10.0** (named). Not v0.11.0.
**D-list:** `[]` (`.nlc/planit/occupancy-identity-v010/d-list.json`)
**Interview:** `.nlc/interview/occupancy-identity-v010/`
**RCA:** `docs/rca/2026-12-20-planit-hash-occupancy-after-sign.md`

**Out of scope:** collapsing Sign this `Tree` (git object) into sha256; skipping `0061.7`; treating `4b73059` as the preventive; cutting a second `release/v*`.

**Gate on deliverables:** FEATURES row; ADR 0110 with Gate/lifecycle; rule file; identity module; landmines with ASSERT:PASS/FAIL; RCA/TODO; `release/v0.10.0` after merge.

---

## CONTROL-LIFECYCLE (blocking — this is a control/gate design)

| Phase | Walkthrough |
| ----- | ----------- |
| **Create** | Occupancy-stable file-walk identity is one function. Occupancy paths stay `armor_occupancy_paths()`. Post-sign file-walk gates call it. |
| **Change** | A new occupancy path is added only to `armor_occupancy_paths()`. The identity omits it by construction. A new file-walk hasher that does not call the identity is refuse. |
| **Sign** | `./release sign` writes occupancy armor. The identity must not move. Checker-digest Sign this last after remanifest. |
| **Ingest** | `./release main` `0061.7` reads Planit evidence / hub digest that call the identity. A valid sign cannot stale those fingerprints. |
| **Rotate** | Occupancy path add is the analog of rotate. Identity function body change is a verifier change: staging + activate when the path is self-ref. |
| **First bootstrap** | Existing occupancy paths already exist. No new bootstrap signature. Live verifier stays until activate. |
| **Known-bad (legitimate verifier change)** | Changing the identity (or `planit_identity.py` / `gate_set.py`) succeeds only through `staging/<id>/` then atomic activate. `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`. Loading the mutated live file as the verifier to ingest its own signature is FAIL. |

Self-ref today: `tools/nouns/gate_set/gate_set.py`, `tools/nouns/planit_identity/planit_identity.py`. After the identity exists, re-run `python3 tools/derive-self-ref-set.py`. If the new module is in the set, it is staged too.

---

## Product statements (PLANIT 3)

1. **ADR 0110** — Occupancy completeness is one occupancy-stable file-walk identity. A second independent `rglob`/`ls-files` tree hash is refuse.
2. **Rule** — If a tool hashes a worktree or `git ls-files` inventory as a tree fingerprint for a post-sign gate, then it is that identity or it calls it.
3. **Boundary** — Identity in; occupancy-stable digest out; failure: second file-walk hasher or occupancy write moves the identity.
4. **Goal** — Merge the bound change into `release/v0.10.0`, remanifest once, Sign this last, `./release main`, `./release tag`.

---

## Steps

| # | Step | Kind | Leaf / procedure | Stop predicate | Audit hook |
| - | ---- | ---- | ---------------- | -------------- | ---------- |
| 1 | Write the v0.10.0 FEATURES.md row for occupancy-stable tree identity (why: sign then main must not grow a skip list) | story | product-features-ssot | Row exists under v0.10.0 with why | grep FEATURES.md |
| 2 | Propose ADR 0110: occupancy completeness is one occupancy-stable tree identity; a second independent tree hash is refuse; include CONTROL-LIFECYCLE | ADR | bbp-proposer | `adrs/0110-*.md` exists; Status Proposed or Accepted; lifecycle section present | path |
| 3 | Add the ADR 0110 if-then rule and bind it | rule | ADR 0007 | Rule id in `rules/`; ADR cites it | path |
| 4 | Stage live self-ref edits (gate_set.py and planit_identity.py; any new path derive-self-ref-set adds) | requirement | ADR 0055 | Candidates under `staging/<id>/`; live paths unchanged until activate | `fitness-live-self-ref-activation` |
| 5 | Implement the occupancy-stable file-walk identity (staged); occupancy paths stay armor_occupancy_paths() | requirement | bbp-proposer | One function; placeholder occupancy does not change its digest | unit/landmine |
| 6 | Collapse source_tree_hash and content_digest_excluding onto that identity | requirement | bbp-proposer | No second ls-files/rglob sha256 walk | AST landmine (step 9) |
| 7 | Make tree_without_armor and worktree_tree_hash strip armor_occupancy_paths() | requirement | bbp-proposer | Sign this Tree and worktree git tree omit occupancy | before/after occupancy bytes |
| 8 | Change the occupancy landmine to: identity unchanged under placeholder armor; retire named fingerprint-list completeness | gate | landmine | Named hub+derive+planit list is not completeness; identity before==after | `assert-gate-set-manifest-placeholder-sidecar-fails` |
| 9 | Add the AST landmine: a second rglob/ls-files tree hasher that does not call the identity is ASSERT:FAIL | gate | landmine | Known-bad specimen FAIL; live tree PASS | new assert-fails |
| 10 | Prove assert-verifier-change-via-staging-passes ASSERT:PASS | gate | CONTROL-LIFECYCLE | Command prints ASSERT:PASS | that command |
| 11 | Accept ADR 0110 (Status: Accepted) | ADR | human Status flip then sidecar | Status: Accepted | ADR header |
| 12 | Mark RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN preventive done on the RCA record and TODO | RCA | rca record | TODO preventive ✔; record says implemented | TODO grep |
| 13 | Activate self-ref swap in the same change as regenerated pins | requirement | `activate-gate-machinery` | Live bytes match staged; fitness-live-self-ref-activation MET | activate + fitness |
| 14 | Commit the change branch | git | git | Commit on change branch; not a commit on `release/v0.10.0` yet | `git log` |
| 15 | Merge the change branch into release/v0.10.0 | git | git merge | `release/v0.10.0` contains the identity commit | `git merge-base --is-ancestor` |
| 16 | Remanifest once | derive | `regen-derived-release-state` | One remanifest after all members written | fitness-derived-release-state |
| 17 | Run ./release validate | 0061 | `./release` | `RELEASE_VALIDATE` success | command |
| 18 | Run sign-needed for ADR 0110 sidecar and gate-set if the hash moved | ADR 0052 | `sign-needed.py` | Accepted ADR 0110 sidecar verifies; gate-set sidecar verifies if remanifested | `sign-needed --dry-run` empty for those |
| 19 | Sign this checker-digest last | ADR 0057 | human clearsign | Armor pasted; Content-SHA256 matches digest; Tree matches `tree_without_armor` | Sign this block |
| 20 | Run ./release sign --armor | 0061 | `./release sign` | `RELEASE_SIGN:DONE` | command |
| 21 | Run ./release main | 0061.7 | `./release main` | `RELEASE:DONE` or merge to main succeeds; not `CI:FAIL fitness-planit-identity-evidence` | command |
| 22 | Run ./release tag | 0061 | `./release tag` | Tag `v0.10.0` exists on that commit | `git tag` |

**Stop:** do not start step *n+1* until step *n* stop predicate is PASS, FAIL, or `skip: <reason>`.

---

## Bind (PLANIT 4)

| Statement | Bind |
| --------- | ---- |
| Occupancy identity law | ADR 0110 (new); ADR 0057 occupancy; ADR 0050 content identity; ADR 0055 staging; ADR 0025 RCA depth |
| File-walk collapse | ADR 0110; NLC-0110-01 (rule from step 3) |
| Self-ref edits | ADR 0055; `fitness-live-self-ref-activation`; `assert-verifier-change-via-staging-passes` |
| Sign then main | ADR 0061 items 6–7, 10; ADR 0052 sidecars; ADR 0057 checker-digest |
| Merge target | User: v0.10.0; ADR 0044 trunk after `./release main` |
| Charter | Always on; class F |
| RCA | RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN one thing |

---

## Metrics / gates (ADR 0010)

- `python3 tools/assert-gate-set-manifest-placeholder-sidecar-fails.py` → `ASSERT:PASS`
- New AST landmine → `ASSERT:PASS` on live tree; specimen with a parallel rglob hasher → `ASSERT:FAIL` then PASS when routed through identity
- `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`
- `python3 tools/fitness-planit-identity.py` → `PLANIT_IDENTITY:MET` after occupancy bytes change
- `python3 tools/validate-rca-packet.py docs/rca/2026-12-20-planit-hash-occupancy-after-sign.packet.json` → `RCA_PACKET:MET`
- `./release validate` then `./release sign --armor` then `./release main` then `./release tag`

---

## Risks

- `4b73059` bandage hides the class until step 9 exists; do not ship the tag with only that bandage.
- Activate without staging is a live self-ref refuse.
- Remanifest after Sign this is a new document.
- `TODO` is a gate-set member; step 12 before step 16.

## Rollback

Leave `release/v0.10.0` at `38cf677` if this change branch is not merged. Do not tag `v0.10.0` without the identity.
