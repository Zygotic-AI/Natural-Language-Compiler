# RCA: Planit used a git commit as operational-evidence specimen identity

**Date:** 2026-12-20
**Queue id:** RCA-PLANIT-COMMIT-AS-EVIDENCE-IDENTITY
**Status:** open (record + packet; preventive not implemented)
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** The scan failed because execute used git commit 8a9d59e as the name of the known-bad specimen in files that are operational evidence.

---

## 1. Error condition

**Observed.** After skip-list-growth execute remanifested (`11a2b5b` on `release/v0.10.0`):

```
python3 tools/fitness-no-history-ids-in-evidence.py
VIOLATION examples/rca-packet-skip-list-growth/README.md pins commits: 8a9d59e
VIOLATION tools/nouns/assert_rca_packet_skip_list_growth_fails/assert_rca_packet_skip_list_growth_fails.py pins commits: 8a9d59e
RESULT:NOT_MET
```

**Observed.** Those two paths are ADR 0050 scan roots (`examples/*.md`, `tools/nouns/assert_*.py`). `8a9d59e` resolves to a commit in this repo. The packet JSON under `examples/rca-packet-skip-list-growth/` did not contain that token.

**Observed.** Plan steps 7 and 10 named the specimen `8a9d59e` skip-list-growth packet shape. CONTROL-LIFECYCLE first bootstrap: reconstructed `8a9d59e` shape. Bind table listed ADR 0025, 0055, 0061, 0052, 0057, 0044 — not ADR 0050. Named 6.5 metrics were packet `NOT_MET` / landmine `ASSERT:PASS`, not content-identity fitness. Step 16 remanifested; the fitness ran at `./release validate`.

**Not inferred.** The instance strip of those two pins (`95e0f80`) made the fitness `RESULT:MET`. That patch is not this RCA’s one thing. `docs/rca/` citing `8a9d59e` is allowed (ADR 0050: provenance may retain historical commit citations).

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| examples README and landmine assert pin resolvable commit `8a9d59e` | Planit execute wrote those ADR 0050 scan-root files using the git commit as the specimen name, following product statements that identified the specimen by that commit |
| Planit execute wrote those ADR 0050 scan-root files using the git commit as the specimen name, following product statements that identified the specimen by that commit | Planit product statements for ADR 0050 scan-root paths may use a git commit as specimen identity; content-identity fitness is not a produce-close |

**Stop test.** The one thing changes **Planit product statements for ADR 0050 scan-root paths may use a git commit as specimen identity; content-identity fitness is not a produce-close**. That process is not an output of another process we control, because it is the written Planit generate/bind loop plus ADR 0050 Decision 5 placing the first required fail at `./release validate`. One more climb is “who pasted `8a9d59e` into the README,” which names an agent (ADR 0025 forbids).

Fail this test:

- Strip the two pins — output.
- Fix the plan wording — the plan is Planit’s output.
- “Also run `fitness-no-history-ids-in-evidence` before remanifest” while product statements still identify the specimen by git commit — local recovery of the remaining identity-leak loop: (a) name by commit (b) catch the pin (c) strip (d) remanifest again.

---

## 3. Impact / scope

Hub Planit execute of files under the ADR 0050 evidence scan. A generate can PASS its named packet/landmine metrics, remanifest, and only then fail `./release validate` / 0061.7 (full release-profile fitness). Each catch costs a second remanifest and a new gate-set document. Adopter `Released-by:` is unchanged.

---

## 4. Timeline

- ADR 0050: evidence binds to content, not git history; `docs/rca/` may cite commits; operational gates do not; enforcement named as `./release validate`.
- Interview F-2 / DK-1 cited `git show 8a9d59e` as provenance of the occupancy RCA packet. That citation is legal in RCA records.
- Planit plan `rca-stop-test-loop-v010` used that commit as the specimen **name** for examples and the landmine.
- Execute wrote the token into README and the landmine label.
- Remanifest `11a2b5b`; Sign this shown; then the content-identity fitness `NOT_MET`.
- `95e0f80` dropped the pins; remanifest `09138aa`. Fitness `MET`. Instance closed; class not.

---

## 5. Mechanism on reproduction

**Confirmed.** `git show 11a2b5b:examples/rca-packet-skip-list-growth/README.md` contains `reconstructed 8a9d59e shape`. `git show 11a2b5b:tools/nouns/assert_rca_packet_skip_list_growth_fails/assert_rca_packet_skip_list_growth_fails.py` labels the specimen `"8a9d59e shape"`. `commit_pins_in_text` resolves `8a9d59e` to a commit. `should_scan` is true for those paths.

**Confirmed.** Plan bind and ADR 0010 metrics omitted ADR 0050. Planit 6.5 gated other commands. ADR 0050 Decision 5 names `./release validate` as the enforcement site, so generate treated content-identity as a later release check.

**Confirmed (loop).** Operating model: write scan-root files → remanifest → validate content-identity → strip commit names → remanifest. That is let-the-class-fail-then-reactively-resolve. Moving only the fitness earlier, while statements still use a git commit as the name, is the same loop one stage sooner.

---

## 6. The one thing

**Planit product statements that write ADR 0050 scan-root paths identify those artifacts by content only** (path, packet fields, content digest). A resolvable git commit is not a name for those artifacts. Bind of those statements is unbound without ADR 0050. Generate of those paths is refuse until `python3 tools/fitness-no-history-ids-in-evidence.py` is `RESULT:MET`.

That replaces: those statements may inherit an RCA provenance handle (git commit) as specimen identity, with content-identity fitness first required at `./release validate` after remanifest.

Interview and `docs/rca/` may still cite commits. Crossing into operational evidence rebinds identity to content **before** generate, not after the scan fails.

---

## 7. Prevention test

If **Planit product statements for ADR 0050 scan-root paths may use a git commit as specimen identity; content-identity fitness is not a produce-close** had been replaced **before** execute of plan steps 7 and 10, **those steps could not have used `8a9d59e` as the specimen name in `examples/rca-packet-skip-list-growth/README.md` and `tools/nouns/assert_rca_packet_skip_list_growth_fails/assert_rca_packet_skip_list_growth_fails.py`** because that token is a resolvable commit and those paths are scan roots: the statements would have been unbound, and generate would have been refuse until the content-identity fitness was `MET`. Remanifest would not have started with those pins. `./release validate` would not have been the first fail of that class.

---

## 8. Contributing factors

- ADR 0050 Decision 5 names `./release validate` as the enforcement site, which matches where the miss was found.
- Interview F-2 correctly pointed at a historical packet with a commit; the leak was using that handle as the fixture name.
- Named 6.5 metrics (packet validator, skip-list landmine) were green on the same tree that failed content-identity.
- The instance pin-drop is detection cleanup, not prevention.

---

## 9. Preventive action

Track: `TODO` row RCA-PLANIT-COMMIT-AS-EVIDENCE-IDENTITY preventive. Bind ADR 0050 on Planit produce of scan-root paths; product statements name those artifacts by content; generate refuse-closed on `python3 tools/fitness-no-history-ids-in-evidence.py`.

**Verification (after preventive):** a Planit produce of an `examples/*.md` or `tools/nouns/assert_*.py` file that contains a resolvable commit cannot complete 6.5. `python3 tools/fitness-no-history-ids-in-evidence.py` → `RESULT:MET` before remanifest. Re-run of the original command on a tree that still names a specimen by commit → `NOT_MET`.

---

## 10. Follow-up

None for prevention. Do not add a skip-list of forbidden hex strings. Do not scan `docs/rca/` (provenance remains out of the 0050 scan). The instance pin-drop on `95e0f80` stays; it does not close this record.
