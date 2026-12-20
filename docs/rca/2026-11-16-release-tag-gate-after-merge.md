# RCA — 2026-11-16-release-tag-gate-after-merge

## Verdict

**Result:** PASS (analysis completeness — not “fix applied”; copied from the exit code below)

**Evidence:** `node /home/rpickett/workspace/Zygotic-AI/zyprompt/metaprompts/scripts/validate-rca-record.mjs docs/rca/2026-11-16-release-tag-gate-after-merge.md` → exit 0

**The one thing:** The release skill gate must block the ship PR unless nlc_release_tag_gate.py and release_prep_surfaces agree on one tree.

**Next:** Apply §8 in a separate `/planit` run. Do not tag merge `0c68920`. Do not treat a second hand edit of the shipped-tag sentences as the fix.

---

## 1. Error condition

A hub release that `./release` has already driven through the ship pull request still cannot be tagged. The merge commit is an illegal tag target, and the only prose that would make it legal is prose the release writer will not emit and the release skill tells the operator not to write.

error_condition: `./release` reached `CREATE_LOCAL_TAG` on merge `0c68920fd75240f894b0a88cfa61c4f911c7d815` and `python3 tools/nlc_release_tag_gate.py --check` exited non-zero (`RELEASE_TAG_GATE:NOT_MET`). The same commit’s push to `main` failed fitness for the same sentences.

Evidence:

```text
Planner: phase=TAG_READY action=CREATE_LOCAL_TAG kind=REPAIR
RELEASE_TAG_GATE:NOT_MET
  Commit: 0c68920fd752  Tag: v0.8.0
  - FINDINGS.md Shipped git tag v0.7.0 does not match allowed ['0.8.0']
  - DESCRIBE.md Current ship Last tagged ship v0.7.0 does not match allowed ['0.8.0']
RELEASE:NOT_MET phase=BLOCKED action=BLOCKED
Gap: BLOCKED_CREATE_LOCAL_TAG_FAILED
```

`main` push fitness run `43833951394` on that merge (`Merge pull request #78`) failed with the same two `VIOLATION` lines from `fitness-findings-shipped-tag-sync.py`.

Resolution table (blocking inputs):

| Input | Value |
| --- | --- |
| Error condition | Tag gate non-zero on merge `0c68920` after ship PR #78; main fitness `43833951394` failed the same sentences |
| Repo / subpath | `Zygotic-AI/Natural-Language-Compiler` repository root |
| Severity | incident — write this file |

Scope of this record: why the first ship merge cannot take the tag. The release-branch ruleset (direct push rejected; side branch plus pull request required) made the repair expensive. It is a contributing factor, not this root. `assert-release-preflight` also fails on `main` while the version file is ahead of the last tag; that fires even on a tag-legal tree and is a separate condition (§9).

## 2. Impact / scope

`v0.8.0` is not tagged. `origin/main` is at the untaggable merge. A later hand edit (`cae5f8b` on `v080-shipped-tag-phrase`, pull request #85) can satisfy both checks at once, but only by doing the rewrite the prep writer refuses and the release skill forbids. That edit is a second release cycle (side branch, offer gate, fitness, fast-forward, another ship pull request, another merge) before a tag is possible. The first merge did not ship.

In scope: `release/v0.8.0` → `main` for version `0.8.0`. Out of scope: changing the release-line ruleset, retagging, or tagging `0c68920`.

## 3. Timeline

1. Release-line tree `6e9538d` matched the prep writer: `FINDINGS.md` / `DESCRIBE.md` say the line is not tagged yet and the shipped tag is `v0.7.0`. `integrity/nlc-version.json` says `0.8.0`.
2. `./release` fast-forwarded `release/v0.8.0` and stopped at `EXIT_AWAIT` for ship pull request #78. The tag gate had not been run on that tree.
3. Pull request #78 merged as `0c68920` (2026-11-16T08:46:17Z). Planner moved to `TAG_READY` / `CREATE_LOCAL_TAG`.
4. Tag gate exited non-zero. Allowed phrase set on a tag commit is only the version-file value (`['0.8.0']`).
5. `main` fitness on that push failed the same check.
6. A hand edit of those two version numbers to `v0.8.0`, leaving the “not tagged yet” sentence, then passed `fitness_findings_shipped_tag_sync.py --tag-time` and `fitness_release_prep_script_match.py` locally (`RESULT:MET`). The prep writer would not have produced that edit.

## 4. The one thing

error_condition: `./release` tagged nothing after the ship merge because the release-line tree fails `nlc_release_tag_gate.py`.

one_thing: The release skill gate must block the ship PR unless nlc_release_tag_gate.py and release_prep_surfaces agree on one tree.

The ship pull request is the last reversible step. `goals/hub_release/execute.sh` `CREATE_PR` calls `tools/pr-offer-gate.py` and does not call `tools/nlc_release_tag_gate.py`. `.agents/skills/release/SKILL.md` tells the procedure to go from `await_merge` straight to `./release`, and it marks the tag gate optional only at `tag_ready` (after the merge). The same skill says `FINDINGS.md` and `DESCRIBE.md` must not call the untagged version the tagged ship and must not name a tag that is not on `origin/main`.

That is the opposite of the tag gate. `check_findings_describe_identity` in `tools/nouns/nlc_release_tag_gate/nlc_release_tag_gate.py` calls `check_surfaces` with `on_main_or_tag=True`. `_allowed_phrase_versions` in `tools/nouns/fitness_findings_shipped_tag_sync/fitness_findings_shipped_tag_sync.py` then allows only the version-file value. `render_findings` / `render_describe` in `tools/nouns/release_prep_surfaces/release_prep_surfaces.py` keep the previous shipped-tag phrase and will not rewrite it to the version being cut. A tree the writer emits, which the skill says to keep, fails the tag gate the moment it is the merge commit. Nothing in the release skill stops the ship pull request before that.

Highest upstream control that passes the poke-yoke bar: the release skill gate refuses the ship pull request unless the release-line tree passes `nlc_release_tag_gate.py`, and `release_prep_surfaces` emits the only phrases that gate accepts. A gate with no satisfiable tree does not make a first-try release possible. The skill and the writer have to enforce one contract.

Rejected as the apex: “edit the two sentences after the merge” (symptom, and it is what the skill forbids), “the operator merged too early” (human), “the procedure missed the optional tag gate” (inference). The optional tag gate is the missing control, not the root sentence.

## 4b. System layer classification

| Layer | Implicated? | Evidence | Recommended control (summary) |
| ----- | ----------- | -------- | ----------------------------- |
| L0 Symptom | Y | `RELEASE_TAG_GATE:NOT_MET` on `0c68920`; main fitness `43833951394` prints the same two sentence violations | Keep the tag gate refusing that commit (secondary / not sufficient alone) |
| L1 Local system | Y | `render_findings` documents “Do not rewrite” the shipped-tag phrase; `_allowed_phrase_versions` on a tag/main tree returns only `file_ver`; `CREATE_PR` does not run the tag gate | One writer/checker contract: prep output must pass `check_findings_describe_identity` with `on_main_or_tag=True` |
| L2 Meta-system | Y | `.agents/skills/release/SKILL.md` forbids naming the version being cut as the shipped tag, and §3 marks `nlc_release_tag_gate.py` optional at `tag_ready` after `EXIT_AWAIT` | Release skill gate blocks the ship pull request until that same contract exits 0 |

## 5. Prevention test

If the release skill gate blocked the ship pull request unless `nlc_release_tag_gate.py` and `release_prep_surfaces` agreed on one tree, merge `0c68920` could not have been reached, because `./release` would have exited non-zero at `CREATE_PR` on a tree whose shipped-tag sentences were still `v0.7.0`.

```
prevention_test:
cmd: node -e "const fs=require('fs'); const s=fs.readFileSync('.agents/skills/release/SKILL.md','utf8'); const blocks=/nlc_release_tag_gate\\.py/.test(s) && /before the ship pull request/i.test(s) && !/\\*\\*tag_ready:\\*\\* optional `python3 tools\\/nlc_release_tag_gate\\.py/.test(s); if(!blocks) process.exit(1);"
```

That command checks the skill gate text only. It does not tag, merge, or edit product code. It exits non-zero on today’s skill, which still says the tag gate is optional at `tag_ready`.

## 6. Poke-yoke (mandatory — apex)

| Field | Value |
|-------|-------|
| poke_yoke | The release skill gate makes `CREATE_PR` impossible unless `python3 tools/nlc_release_tag_gate.py --check --commit HEAD --skip-verify-deep --tag <planned_tag>` prints `RELEASE_TAG_GATE:MET` and `python3 tools/nouns/fitness_release_prep_script_match/fitness_release_prep_script_match.py` prints `RESULT:MET` on that same tree. Non-zero blocks the ship pull request. Fail closed. |
| on_trip | `auto: ./release does not call tools/pr-offer-gate.py for the ship pull request; it exits non-zero and prints the tag-gate violation lines. remediate: python3 tools/nouns/release_prep_surfaces/release_prep_surfaces.py --write` so the writer emits the phrases the tag gate accepts, then re-run the two commands above. Do not run `python3 tools/pr-offer-gate.py` until both exit 0. |
| guarantee | After this gate is in the release skill and the writer emits a tag-legal tree, `./release` cannot enter `EXIT_AWAIT` on a tree that `nlc_release_tag_gate.py` will reject. The merged-but-untaggable state cannot be reached through the release procedure. |

## 7. Contributing factors

- The release skill’s “must not name a tag that is not on origin/main” sentence steers the closeout toward the prose the tag gate rejects. That is a skill defect, not a memory slip. It is why the L2 row exists.
- `release/*` rejects a direct push (`release-line-no-direct-push`). Repairing the sentences after the merge costs another side branch, another offer-gate verify, and another ship pull request. That amplified the miss. It did not cause `RELEASE_TAG_GATE:NOT_MET`.
- `assert-release-preflight` on `main` fails while `integrity/nlc-version.json` is ahead of the last git tag (“bump version only on release/v*”). That failure was also in run `43833951394`. It would still fire on a tag-legal merge, before the tag exists. Separate condition (§9). Not this root.
- Hand-editing the two version numbers and leaving “not tagged yet” happens to pass both local checks, because the writer does not rewrite an existing shipped-tag number. The writer will not produce that edit. Doing it again is not the control.

## 8. Recommended preventive actions

Numbered L2, then L1, then L0. None of these are applied in this record.

### 8.1 Meta-system (L2)

| Field | Value |
|-------|-------|
| layer | L2 |
| status | recommended |

status: recommended
| Owner | hub maintainer, in a later apply run |
| Path / artifact | `.agents/skills/release/SKILL.md` (the `/release` skill). The blocking row sits before step 5b’s ship pull request. `goals/hub_release/execute.sh` `CREATE_PR` must call the same check so a caller that skips the skill still cannot open the ship pull request. |
| poke_yoke | Ship pull request creation is impossible until `nlc_release_tag_gate.py --check` on the release-line `HEAD` exits 0. Delete the `tag_ready: optional` tag-gate line. Replace the sentence that forbids naming the version being cut as the shipped tag with the contract in §8.2. |
| on_trip | `auto: ./release exits non-zero before tools/pr-offer-gate.py and prints the tag-gate lines. remediate: python3 tools/nlc_release_tag_gate.py --check --commit HEAD --skip-verify-deep --tag <planned_tag>` then `python3 tools/nouns/fitness_release_prep_script_match/fitness_release_prep_script_match.py`. Both must exit 0 before `python3 tools/pr-offer-gate.py --base main --head <release-branch>`. |
| guarantee | A release skill run cannot wait on a ship merge whose tree the tag gate will reject. |
| Verification command | `cmd: node -e "const fs=require('fs'); const s=fs.readFileSync('.agents/skills/release/SKILL.md','utf8'); if(!/nlc_release_tag_gate\\.py/.test(s)) process.exit(1); if(!/before the ship pull request/i.test(s)) process.exit(1); if(/tag_ready:\\*\\* optional/.test(s)) process.exit(1);"` |
| Apply via | separate `/planit` / `/awl-run` / `/zp-do` / explicit apply — **not** `/conduct-rca` |

### 8.2 Local system (L1)

| Field | Value |
|-------|-------|
| layer | L1 |
| status | recommended |

status: recommended
| Owner | hub maintainer, in a later apply run |
| Path / artifact | `tools/nouns/release_prep_surfaces/release_prep_surfaces.py` (`render_findings`, `render_describe`) and `tools/nouns/fitness_findings_shipped_tag_sync/fitness_findings_shipped_tag_sync.py` (`_allowed_phrase_versions`). One contract, used by both. |
| poke_yoke | `write_all` for version V sets “Shipped git tag” and “Last tagged ship” to V. `check_findings_describe_identity` with `on_main_or_tag=True` accepts that output and rejects a previous-tag phrase. A tree cannot pass `fitness_release_prep_script_match.py` and fail the tag-gate identity check. Fail closed on mismatch. |
| on_trip | `auto: python3 tools/nouns/release_prep_surfaces/release_prep_surfaces.py --write` rewrites the two phrases to the version file, then the script-match check exits 0 only for that output. `remediate: python3 tools/nouns/fitness_findings_shipped_tag_sync/fitness_findings_shipped_tag_sync.py --tag-time` must print `RESULT:MET` on the writer’s output before any ship pull request. |
| guarantee | The prep writer’s output for the version being cut is a tree the tag gate’s identity check accepts. The v0.7.0-phrase tree that reached `0c68920` cannot pass script-match and the tag gate at the same time. |
| Verification command | `cmd: node -e "const {execFileSync}=require('child_process'); const py='python3'; const prep=execFileSync(py,['tools/nouns/fitness_release_prep_script_match/fitness_release_prep_script_match.py'],{encoding:'utf8'}); const tag=execFileSync(py,['tools/nouns/fitness_findings_shipped_tag_sync/fitness_findings_shipped_tag_sync.py','--tag-time'],{encoding:'utf8'}); if(!prep.includes('RESULT:MET')) process.exit(1); if(!tag.includes('RESULT:MET')) process.exit(1);"` |
| Apply via | separate `/planit` / `/awl-run` / `/zp-do` / explicit apply — **not** `/conduct-rca` |

### 8.3 Symptom containment (L0)

Secondary / not sufficient alone. The tag gate already stopped the bad tag. Keeping it does not make the next release succeed on the first merge.

| Field | Value |
|-------|-------|
| layer | L0 |
| status | recommended |

status: recommended
| Owner | hub maintainer, in a later apply run |
| Path / artifact | `tools/nouns/nlc_release_tag_gate/nlc_release_tag_gate.py` on commit `0c68920fd75240f894b0a88cfa61c4f911c7d815` |
| poke_yoke | Do not relax `check_findings_describe_identity` so that `v0.7.0` is allowed when the version file is `0.8.0`. `CREATE_LOCAL_TAG` stays non-zero on `0c68920`. Progress toward tag `v0.8.0` on that commit is impossible. |
| on_trip | `remediate: do not run git tag v0.8.0 0c68920fd75240f894b0a88cfa61c4f911c7d815. Re-run python3 tools/nlc_release_tag_gate.py --check --commit 0c68920fd75240f894b0a88cfa61c4f911c7d815 --tag v0.8.0 and leave it non-zero until a later merge commit passes.` |
| guarantee | `v0.8.0` cannot be created on `0c68920` while those sentences name `v0.7.0`. |
| Verification command | `cmd: node -e "const {execFileSync}=require('child_process'); try{execFileSync('python3',['tools/nlc_release_tag_gate.py','--check','--commit','0c68920fd75240f894b0a88cfa61c4f911c7d815','--skip-verify-deep','--tag','v0.8.0'],{encoding:'utf8'}); process.exit(1);}catch(e){if(!String(e.stderr\|\|e.stdout\|\|'').includes('NOT_MET')&&!(e.status>0)) process.exit(1);}"` |
| Apply via | separate `/planit` / `/awl-run` / `/zp-do` / explicit apply — **not** `/conduct-rca` |
| note | secondary / not sufficient alone |

## 9. Follow-up

Not a substitute for §6 or §8.

`assert-release-preflight` fails on `main` whenever the version file is ahead of the last tag, including the minute after a legal ship merge and before `./release` creates the tag. Run `43833951394` showed that beside the phrase violations. That is a different error condition (a required merge is definitionally red). It needs its own RCA if the first green `main` push is part of “first try.” Do not clear it by ignoring `RESULT:NOT_MET`.

Detection already present: `RELEASE_TAG_GATE:NOT_MET` and `BLOCKED_CREATE_LOCAL_TAG_FAILED`. They fire too late to save the first merge. They stay; they are not the apex.
