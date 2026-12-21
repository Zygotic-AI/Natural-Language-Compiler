# Plan: Planit bind-time content identity for ADR 0050 scan-root produce

**Planit:** planit-0050-bind-identity-v010
**Outcome:** Perform the correction: a Planit product statement that writes a path in the ADR 0050 scan (evidence identity: content, not git history) is unbound unless that artifact is identified by content only (path, packet fields, digest). A resolvable git commit is not a name for it. Applicability of ADR 0050 is derived from that path, not recalled. X2 (every applicable ADR bound before emit) refuses emit while unbound. Merge into `release/v0.10.0`.
**Scope (user words):** build the plan to perform this correction; we'll put the change on the v0.10.0 release
**Class:** C (policy around existing Planit bind / X2 / ADR 0050 Decision 1)
**Tier:** T2, multi-step
**Version:** stays **v0.10.0** (in-flight). Not v0.11.0. Patch-class work on that tag.
**D-list:** `[]` (`.nlc/planit/planit-0050-bind-identity-v010/d-list.json`)
**Interview:** `.nlc/interview/planit-0050-bind-identity-v010/`
**Goal MD:** `.nlc/goal-registry/Goal-1-planit-0050-bind-identity-a3cf97c8-ff34-498c-929f-d503be1b8e1f.md`
**RCA:** `docs/rca/2026-12-20-planit-commit-as-evidence-identity.md` (recut in step 1)
**planit_skill_path:** `.agents/skills/planit/SKILL.md`
**planit_skill_sha256:** from `integrity/planit-skill-registry.json` at intake (`PLANIT_IDENTITY:MET`)

**Out of scope:** implementing run-the-scan-then-strip as the correction (6.5 or `./release validate` as the coupling); a skip-list of forbidden hex strings; scanning `docs/rca/`; minting armor; Create PRs; grill-me / EGM / master (those stay v0.11.0); cutting `release/v0.11.0`; skipping `0061.7`; collapsing Sign this Tree into sha256; a new ADR unless execute finds a contract fork.

**Gate on deliverables:** recut RCA packet MET; FEATURES why; staged planit skill Gate/bind; rule NLC-0050-01; X2 NOT_MET/MET; landmine ASSERT; `release/v0.10.0` after merge.

---

## CONTROL-LIFECYCLE (blocking — X2 / reverse-audit is a gate)

| Phase | Walkthrough |
| ----- | ----------- |
| **Create** | After PROCESS/SKILL bind names derived ADR 0050 applicability and content-only identity, X2 refuses emit when a scan-root produce statement uses a resolvable git commit as the name, or omits ADR 0050. |
| **Change** | Derivation reuses `should_scan` from `fitness-no-history-ids-in-evidence` (one scan definition). A new named path in a second list is refuse of skip-list growth. If `derive-self-ref-set` lists reverse-audit, candidates live under `staging/<id>/`. |
| **Sign** | Reverse-audit is not owner-signed armor. Gate-set remanifest after skill/rule/X2 members are written. Sign this last. |
| **Ingest** | `python3 tools/nlc-reverse-audit.py` with plan+audit prints `RESULT:MET` or `NOT_MET`. Landmine asserts the known-bad. |
| **Rotate** | Tightening derivation or adding a specimen is a verifier change: staging + activate when the path is self-ref. |
| **First bootstrap** | Known-bad is a plan/audit fixture whose produce path is in the 0050 scan and whose statement identity is a resolvable commit. Fixture files must not themselves sit in 0050 scan roots. No new bootstrap signature. |
| **Known-bad (legitimate verifier change)** | Changing reverse-audit succeeds only through `staging/<id>/` then atomic activate when that path is self-ref. `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`. Today reverse-audit is not in `integrity/self-ref-set.json`; re-run `python3 tools/derive-self-ref-set.py` after the edit. If it joins, it is staged too. |

Published planit skill is not hand-edited. It stages then copies.

---

## Product statements (PLANIT 3)

1. **Rule NLC-0050-01** — If a Planit product statement writes a path in the ADR 0050 evidence scan, then ADR 0050 is applicable to that statement and the artifact is identified by content only; a resolvable git commit is not a name for it; X2 is `NOT_MET` while unbound.
2. **Boundary** — Plan + audit in; `RESULT:MET` / `NOT_MET` out; failure: scan-root produce whose identity is a resolvable git commit, or whose `applicable_adrs` omits ADR 0050.
3. **Requirement** — Applicability of ADR 0050 is derived from the produce path (`should_scan`), not recalled. Bind of those statements is unbound without content identity. Emit is refuse while unbound.
4. **Goal** — Merge the bound change into `release/v0.10.0`, remanifest once, Sign this last, `./release main`, `./release tag`.

---

## Steps

| # | Step | Kind | Leaf / procedure | Stop predicate | Audit hook |
| - | ---- | ---- | ---------------- | -------------- | ---------- |
| 1 | Recut RCA record and packet to the bind-time one thing | RCA | `/rca` SSOT | Packet `RCA_PACKET:MET`; one thing names bind/X2, not 6.5/validate fitness as the coupling | validate-rca-packet |
| 2 | Write the v0.10.0 FEATURES.md why on this coupling (why on this tag: execute-defect preventive, not grill-me/EGM/master) | story | product-features-ssot | Row under v0.10.0 names bind-time content identity and why this tag | grep FEATURES.md |
| 3 | Stage the planit skill under staging/planit-0050-bind-identity-v010/ (copy `.agents/skills/planit`) | requirement | ADR 0055 / skill staging | Staging tree exists; live `.agents/skills/planit` unchanged until copy-back | path |
| 4 | Amend staged Planit SKILL bind/X2: scan-root produce statements identify by content; applicability derived from path; unbound → no emit | skill | `/planit` SKILL.md | Staged SKILL.md bind/X2 names derived 0050 and content-only identity; default-closed | grep staged file |
| 5 | Amend `docs/nlc/compiler/PROCESS.md` bind the same (PLANIT SSOT) | standard | PROCESS.md | PROCESS bind/X2 names derived 0050 and content-only identity | grep PROCESS.md |
| 6 | Add rule NLC-0050-01 and bind it to X2 / `nlc-reverse-audit` | rule | ADR 0007 | `rules/nlc-0050.json` has NLC-0050-01; gate is `tools/nlc-reverse-audit.py` | path |
| 7 | Copy staged planit skill into `.agents/skills/planit` | requirement | skill activate | Live skill bytes match staged; live edit was not the first write | diff |
| 8 | Implement X2 derive of ADR 0050 from planned produce paths matching `should_scan`; refuse resolvable commit pins on those statements; scan-root produce with 0050 omitted is NOT_MET | requirement | `reverse_audit` | Known-bad NOT_MET; known-good MET; reuse `should_scan`, do not copy a second path list | nlc-reverse-audit |
| 9 | Add landmine: scan-root produce statement with resolvable commit → X2 NOT_MET (fixture not in 0050 scan roots) | gate | landmine | New assert prints ASSERT:PASS on live tree | new assert-fails |
| 10 | Add known-good: same path, content identity, ADR 0050 bound → X2 MET | gate | specimen | Twin used as MET proof | same assert |
| 11 | Re-run derive-self-ref-set; if reverse-audit joined, stage it and activate in this change | requirement | ADR 0055 | `python3 tools/derive-self-ref-set.py`; live self-ref fitness MET | fitness-live-self-ref-activation |
| 12 | Prove assert-verifier-change-via-staging-passes ASSERT:PASS | gate | CONTROL-LIFECYCLE | Command prints ASSERT:PASS | that command |
| 13 | Mark RCA-PLANIT-COMMIT-AS-EVIDENCE-IDENTITY preventive done on the RCA record and TODO | RCA | rca record | TODO preventive ✔; record Status closed / implemented | TODO grep |
| 14 | Commit the change branch | git | git | Commit on change branch; not a commit on `release/v0.10.0` yet | `git log` |
| 15 | Merge the change branch into release/v0.10.0 | git | git merge | `release/v0.10.0` contains the bind-identity commit | `git merge-base --is-ancestor` |
| 16 | Remanifest once | derive | `regen-derived-release-state` | One remanifest after all members written | fitness-derived-release-state |
| 17 | Run ./release validate after sidecars verify | 0061 | `./release` | `RELEASE_VALIDATE` success | command |
| 18 | Sign this gate-set if the hash moved | ADR 0052 | human clearsign | Gate-set sidecar verifies | `sign-needed --dry-run` |
| 19 | Sign this checker-digest last | ADR 0057 | human clearsign | Armor pasted; Content-SHA256 matches digest; Tree matches `tree_without_armor` | Sign this block |
| 20 | Run ./release sign --armor | 0061 | `./release sign` | `RELEASE_SIGN:DONE` | command |
| 21 | Run ./release main | 0061.7 | `./release main` | `RELEASE:DONE` or merge to main succeeds; not `CI:FAIL` | command |
| 22 | Run ./release tag | 0061 | `./release tag` | Tag `v0.10.0` exists on that commit | `git tag` |

**Stop:** do not start step *n+1* until step *n* stop predicate is PASS, FAIL, or `skip: <reason>`.
**Order law:** steps 4–6 before step 8. Step 8 before steps 9–10. Landmine fixtures are not 0050 scan-root files. Step 16 after every new gate-set member. Step 19 after 18. Do not Sign this until remanifest is done. Do not reuse gate-set Sign this `856e4ceb` after these members are written.

---

## Bind (PLANIT 4)

| Statement | Bind |
| --------- | ---- |
| Content-only identity on scan-root produce | ADR 0050 Decision 1; NLC-0050-01 (new) |
| Derived applicability | X2 / `nlc-reverse-audit`; `should_scan` in `fitness-no-history-ids-in-evidence`; `integrity/adr-gates.json` 0050 |
| Skill bytes | ADR 0055 staging; published-skills-not-hand-edited |
| PROCESS SSOT | `docs/nlc/compiler/PROCESS.md` bind + X2 |
| Sign then main | ADR 0061 items 6–7, 10; ADR 0052 sidecars; ADR 0057 checker-digest |
| Merge target | A1: v0.10.0; ADR 0044 trunk after `./release main` |
| Charter | Always on; class C |
| RCA | RCA-PLANIT-COMMIT-AS-EVIDENCE-IDENTITY one thing (recut: bind/X2) |
| Detection remains | ADR 0050 Decision 5 stays; `./release validate` still runs the fitness. That is not the coupling. |

---

## Metrics / gates (ADR 0010)

- Recut RCA packet → `RCA_PACKET:MET`; skip-list growth still `NOT_MET` on known-bad packets
- Staged then live planit skill: bind/X2 names derived 0050 and content-only identity
- PROCESS.md bind/X2 matches
- `python3 tools/nlc-reverse-audit.py` on the commit-name fixture → `RESULT:NOT_MET`
- Known-good content-identity fixture → `RESULT:MET` and ADR 0050 present in applicable_adrs
- New landmine → `ASSERT:PASS`
- `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`
- `python3 tools/fitness-planit-d-list.py` → `RESULT:MET`
- `python3 tools/fitness-no-history-ids-in-evidence.py` → `RESULT:MET` (fixtures not in scan roots)
- `./release validate` then `./release sign --armor` then `./release main` then `./release tag`

---

## Risks

- Implementing 6.5/validate fitness as the correction is this RCA’s own defect class (scan then strip).
- A second copy of `should_scan` paths is skip-list growth. Mitigate: import the existing function.
- Landmine JSON under `examples/` would pin commits and fail ADR 0050. Mitigate: fixtures beside the assert noun, not in scan roots.
- Remanifest after Sign this is a new document. `856e4ceb` is stale once these members exist.
- `TODO` is a gate-set member; step 13 before step 16.
- FEATURES “do not compound Planit skill change” vs this skill edit: step 2 writes why this is the execute-defect preventive, not grill-me/EGM/master.

## Rollback

Leave `release/v0.10.0` at current HEAD if this change branch is not merged. Do not tag `v0.10.0` without bind-time content identity on 0050 scan-root produce.
