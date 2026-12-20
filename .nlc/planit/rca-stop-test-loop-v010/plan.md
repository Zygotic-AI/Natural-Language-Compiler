# Plan: RCA stop test fails local recovery of a remaining loop

**Planit:** rca-stop-test-loop-v010
**Outcome:** Execute the RCA outcome: amend RCA stop test §2.2 so a candidate whose mechanism is local recovery of a remaining global process loop fails; climb until the one thing retires the loop. Then the packet gate that enforces it. Merge into `release/v0.10.0`.
**Scope (user words):** plan the execution of this rca outcome
**Class:** C (policy around existing RCA / packet verbs)
**Tier:** T2, multi-step
**Version:** stays **v0.10.0** (in-flight). Not v0.11.0. Patch-class work on that tag.
**D-list:** `[]` (`.nlc/planit/rca-stop-test-loop-v010/d-list.json`)
**Interview:** `.nlc/interview/rca-stop-test-loop-v010/`
**Goal MD:** `.nlc/goal-registry/Goal-1-rca-stop-test-loop-32a80564-ad1a-49b8-8cbe-d43cc5b650a7.md`
**RCA:** `docs/rca/2026-12-20-rca-closed-on-skip-list-recovery.md`
**planit_skill_path:** `.agents/skills/planit/SKILL.md`
**planit_skill_sha256:** from `integrity/planit-skill-registry.json` at intake (`PLANIT_IDENTITY:MET`)

**Out of scope:** a second org-wide “optimize global before local” standard; a new ADR unless bind finds a contract fork; treating occupancy identity (ADR 0110) as this preventive; keying the gate off the record admitting the next instance; cutting `release/v0.11.0`; skipping `0061.7`; collapsing Sign this Tree into sha256.

**Gate on deliverables:** FEATURES row update; staged rca skill Gate; rule NLC-0025-04; packet specimens + validator; landmine ASSERT:PASS/FAIL; RCA/TODO; `release/v0.10.0` after merge.

---

## CONTROL-LIFECYCLE (blocking — packet validator is a gate)

| Phase | Walkthrough |
| ----- | ----------- |
| **Create** | After §2.2 names the loop-fail clause, `validate-rca-packet` refuses skip-list growth. Specimen: `8a9d59e` shape. |
| **Change** | Skip-list-growth detection is one function in `tools/nouns/validate_rca_packet/`. A new refuse phrase without retiring the loop is refuse of this same class. If `derive-self-ref-set` lists this module, candidates live under `staging/<id>/`. |
| **Sign** | Packet validator is not owner-signed armor. Gate-set remanifest after skill/rule/specimen members are written. Sign this last. |
| **Ingest** | `python3 tools/validate-rca-packet.py <packet>` prints `RCA_PACKET:MET` or `NOT_MET`. Fitness landmine asserts the known-bad. |
| **Rotate** | Adding a specimen or tightening the detector is a verifier change: staging + activate when the path is self-ref. |
| **First bootstrap** | Known-bad is reconstructed `8a9d59e` shape. No new bootstrap signature. Live validator stays until activate when self-ref. |
| **Known-bad (legitimate verifier change)** | Changing `validate_rca_packet.py` succeeds only through `staging/<id>/` then atomic activate when that path is self-ref. `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`. Loading the mutated live file as the verifier to ingest its own signature is FAIL. Today the module is not in `integrity/self-ref-set.json`; re-run `python3 tools/derive-self-ref-set.py` after the edit. If it joins the set, it is staged too. |

Published rca skill is not in the self-ref set. It still stages then copies because published skills are not hand-edited.

---

## Product statements (PLANIT 3)

1. **Rule NLC-0025-04** — If a candidate one-thing’s operating mechanism is local recovery of a remaining global process loop, then the RCA stop test fails and `validate-rca-packet` is `NOT_MET`.
2. **Boundary** — RCA packet in; `RCA_PACKET:MET` / `NOT_MET` out; failure: skip-list growth (add a member to a skip/completeness/landmine set, retire only the previous membership) while the set remains the process.
3. **Requirement** — Stop test §2.2 fails that mechanism, including (a) calculate skip (b) catch the miss (c) add that instance to the list (d) calculate again, and any planned operating model that is let-the-class-fail-then-reactively-resolve. Climb until the one thing retires the loop.
4. **Goal** — Merge the bound change into `release/v0.10.0`, remanifest once, Sign this last, `./release main`, `./release tag`.

**Skip-list-growth (machine):** `fix.adds` adds a named member to a skip / completeness / landmine set, and `fix.retires` retires only the previous membership of that set (the set-as-process remains), and the terminal producer is that set’s completeness check. Do not parse RCA markdown for “next instance.” First creation of a landmine is not this shape. Retiring the list-as-process (occupancy recut) is not this shape.

---

## Steps

| # | Step | Kind | Leaf / procedure | Stop predicate | Audit hook |
| - | ---- | ---- | ---------------- | -------------- | ---------- |
| 1 | Write the v0.10.0 FEATURES.md why on the `/rca` constructed chain row (why: stop test still allowed skip-list close) | story | product-features-ssot | Row under v0.10.0 names the loop-fail clause and why | grep FEATURES.md |
| 2 | Stage the rca skill under staging/rca-stop-test-loop-v010/ (copy `.agents/skills/rca`) | requirement | ADR 0055 / skill staging | Staging tree exists; live `.agents/skills/rca` unchanged until copy-back | path |
| 3 | Amend staged RCA stop test §2.2: a candidate whose mechanism is local recovery of a remaining global process loop fails; climb until the one thing retires the loop | standard | `/rca` SSOT | Staged `references/root-cause-analysis-standard.md` §2.2 contains the loop-fail clause | grep staged file |
| 4 | Amend staged RCA SKILL.md gate so that clause is a blocking stop-test row | skill | `/rca` SKILL.md | Staged SKILL.md Gate names loop-fail; default-closed | grep staged SKILL.md |
| 5 | Add rule NLC-0025-04 and bind it to validate-rca-packet | rule | ADR 0007 | `rules/nlc-0025.json` has NLC-0025-04; gate is `tools/validate-rca-packet.py` | path |
| 6 | Copy staged rca skill into `.agents/skills/rca` (and `.cursor/skills/rca`) | requirement | skill activate | Live skill bytes match staged; live edit was not the first write | diff |
| 7 | Add known-bad specimen: 8a9d59e skip-list-growth packet shape | gate | specimen | `examples/rca-packet-skip-list-growth/kb-skip-list-growth.json` exists; shape matches F-2 | path |
| 8 | Add silent skip-list-growth twin (same fix.adds/retires, no “next instance” prose) | gate | specimen | Twin exists; used only as NOT_MET proof | path |
| 9 | Implement packet validator refuse of skip-list-growth (only after steps 3–5 exist) | requirement | `validate_rca_packet` | Known-bad prints NOT_MET; occupancy recut packet still MET; this RCA packet still MET | validate-rca-packet |
| 10 | Add landmine: 8a9d59e shape NOT_MET; silent twin NOT_MET; occupancy recut MET | gate | landmine | New assert prints ASSERT:PASS on live tree | new assert-fails |
| 11 | Re-run derive-self-ref-set; if validate_rca_packet joined, stage it and activate in this change | requirement | ADR 0055 | `python3 tools/derive-self-ref-set.py`; live self-ref fitness MET | fitness-live-self-ref-activation |
| 12 | Prove assert-verifier-change-via-staging-passes ASSERT:PASS | gate | CONTROL-LIFECYCLE | Command prints ASSERT:PASS | that command |
| 13 | Mark RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY preventive done on the RCA record and TODO | RCA | rca record | TODO preventive ✔; record Status closed / implemented | TODO grep |
| 14 | Commit the change branch | git | git | Commit on change branch; not a commit on `release/v0.10.0` yet | `git log` |
| 15 | Merge the change branch into release/v0.10.0 | git | git merge | `release/v0.10.0` contains the stop-test commit | `git merge-base --is-ancestor` |
| 16 | Remanifest once | derive | `regen-derived-release-state` | One remanifest after all members written | fitness-derived-release-state |
| 17 | Run ./release validate after sidecars verify | 0061 | `./release` | `RELEASE_VALIDATE` success | command |
| 18 | Sign this gate-set if the hash moved | ADR 0052 | human clearsign | Gate-set sidecar verifies | `sign-needed --dry-run` |
| 19 | Sign this checker-digest last | ADR 0057 | human clearsign | Armor pasted; Content-SHA256 matches digest; Tree matches `tree_without_armor` | Sign this block |
| 20 | Run ./release sign --armor | 0061 | `./release sign` | `RELEASE_SIGN:DONE` | command |
| 21 | Run ./release main | 0061.7 | `./release main` | `RELEASE:DONE` or merge to main succeeds; not `CI:FAIL` | command |
| 22 | Run ./release tag | 0061 | `./release tag` | Tag `v0.10.0` exists on that commit | `git tag` |

**Stop:** do not start step *n+1* until step *n* stop predicate is PASS, FAIL, or `skip: <reason>`.
**Order law:** steps 3–5 before step 9. Step 9 before step 10. Step 16 after every new gate-set member. Step 19 after 18. Do not Sign this until remanifest is done.

---

## Bind (PLANIT 4)

| Statement | Bind |
| --------- | ---- |
| Stop-test loop-fail | ADR 0025; RCA standard §2.2; NLC-0025-04 (new) |
| Packet refuse | `tools/validate-rca-packet.py`; NLC-0025-02 (terminal producer) remains; this is not a replacement of non-terminal-fix |
| Skill bytes | ADR 0055 staging; published-skills-not-hand-edited |
| Sign then main | ADR 0061 items 6–7, 10; ADR 0052 sidecars; ADR 0057 checker-digest |
| Merge target | Assumption A1: v0.10.0; ADR 0044 trunk after `./release main` |
| Charter | Always on; class C |
| RCA | RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY one thing |
| Occupancy recut | ADR 0110 stays occupancy; not this preventive |

---

## Metrics / gates (ADR 0010)

- Staged then live rca skill: §2.2 loop-fail clause present
- `python3 tools/validate-rca-packet.py examples/rca-packet-skip-list-growth/kb-skip-list-growth.json` → `RCA_PACKET:NOT_MET`
- Silent twin → `RCA_PACKET:NOT_MET`
- `python3 tools/validate-rca-packet.py docs/rca/2026-12-20-planit-hash-occupancy-after-sign.packet.json` → `RCA_PACKET:MET`
- `python3 tools/validate-rca-packet.py docs/rca/2026-12-20-rca-closed-on-skip-list-recovery.packet.json` → `RCA_PACKET:MET`
- New skip-list-growth landmine → `ASSERT:PASS`
- Existing `python3 tools/assert-rca-packet-nonterminal-fails.py` → `ASSERT:PASS`
- `python3 tools/assert-verifier-change-via-staging-passes.py` → `ASSERT:PASS`
- `python3 tools/fitness-planit-d-list.py` → `RESULT:MET`
- `./release validate` then `./release sign --armor` then `./release main` then `./release tag`

---

## Risks

- Implementing the packet detector before §2.2 is this RCA’s own defect class.
- A word-list heuristic that is itself a skip list. Mitigate: structural adds/retires shape + 8a9d59e specimen, not markdown honesty.
- False FAIL on first creation of a landmine. Mitigate: growth only (retire previous membership, add a member).
- Remanifest after Sign this is a new document.
- `TODO` is a gate-set member; step 13 before step 16.

## Rollback

Leave `release/v0.10.0` at current HEAD if this change branch is not merged. Do not tag `v0.10.0` without the stop-test clause.
