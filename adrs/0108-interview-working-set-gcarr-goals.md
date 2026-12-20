# ADR 0108 — Interview working set, GCARR, Goal MD, D-list, packet receipt, upgrade refuse

- Status: Accepted
- Date: 2026-12-19
- Revision: 1
- Deciders: Human manager
- Class: C (process)
- Corpus: nlc
- Decision-point: interview-working-set-gcarr-goals
- Version class of this change: **minor** (new interview/Planit process surface on the v0.10.0 line; not a published-contract break)

## Context

Interview output was a single bind-ready packet. Chat was treated as the board. Goals had no durable identity outside compile emit `goals/`. Planit produces did not record a dependency hunt. `./nlc upgrade` could run while an interview or Planit session was still open. Published skill bytes were at risk of hand edits.

Related law stays: [ADR 0012](0012-rule-adoption-conflicts.md) (interview as UC1), [ADR 0014](0014-semver-upgrade-steps-and-noop-migrations.md) (upgrade chain), [ADR 0018](0018-human-cli-interview-on-gap.md) (five-part gap), [ADR 0021](0021-verify-fast-and-deep.md) (packet before compile), [ADR 0030](0030-pipeline-wiring.md) (emit-manifest), [ADR 0036](0036-inference-only-human-surface.md) (human goal + policy), [ADR 0054](0054-published-skill-author-contract.md) (skill author contract), [ADR 0055](0055-staged-activation-of-gate-machinery.md) (staging activate). Constraint stack remains [ADR 0062](0062-constraint-stack.md) — not identity lock.

## Decision

1. **Interview working folder.** `.nlc/interview/<id>/` holds one file per [NLC object](../docs/TERMS.md#nlc-object) (keep-list + context). Raw transcript is not SSOT.
2. **Review then GCARR then integrate.** Numbered repeat-back; human accepts the list; then GCARR; then integrate. Merge; fail closed on conflict. `/planit` always starts an extract cycle.
3. **GCARR board.** Per interview/Planit run. Prefixes `G` `C` `A` `R` `Rec`. States `open` | `resolved` | `withdrawn`. `Rec` only if it did not arise from G/C/A/R. Extract ids `Goal-n` `F-n` `DK-n` `Const-n` (`Const` maps to [requirement](../docs/TERMS.md#requirement)). Interview is not finished while any identified item is `open`. List-open-only when the human asks for a list.
4. **Goal MD.** One file `Goal-<n>-<slug>-<guid>.md` under `.nlc/goal-registry/` (not compile emit `goals/`). `guid` is identity; `n` is a label. Status `accepted` | `proven` | `parked`. `depends-on` is a guid. `blocks-execute` defaults **on**. Execute waits until the other Goal is `proven`, or the human accepts the flag off after planning enough. Chain is direct guid only; nested wait is because B is not proven until C. External APIs are Facts, not `depends-on`.
5. **Planit D-list.** After GCARR, Planit hunts dependencies, annotates `none` as `[]` or a guid list, writes that array on every Planit produce (`d-list.json` and emit-manifest `d_list`). Gate: file exists, JSON array, schema-valid. Empty array **PASS**. Missing file **FAIL**.
6. **Packet is a receipt.** `.nlc/interview-packet.json` stays UC1 bind-ready. Bodies live in MD. Integrate fills packet strings from accepted ids. Historical packets remain valid (`additionalProperties: true`; no new required keys).
7. **Upgrade refuse.** `./nlc upgrade` refuses while interview keep-list files are unpromoted or `.nlc/planit-in-progress.json` exists. Outcomes named: finish, abandon, migrate.
8. **Published skill bytes.** Change only under Planit: stage, identity/author-check, then copy. Planit `SKILL.md` is self-ref: live copy waits on signed activate ([ADR 0055](0055-staged-activation-of-gate-machinery.md)). Unsigned activate is incomplete, not done.

## Consequences

- Schemas under `integrity/schemas/` for working-set, Goal MD, GCARR board, D-list.
- Fitness and landmines named in this change.
- FEATURES records Goal-1 on the v0.10.0 line (GitHub #143). Goal-2 `/release` and Goal-3 Upcoming 7 are not this decision.
- New ADR stays **Proposed** until the owner signs.

## Rejected

- GCARRD (dependencies on the GCARR board). D is a Planit produce field.
- Copy-from-chat as integrate.
- Putting accepted Goal MD under `goals/` (that path is compile emit).
- Treating an existing `release/v*` branch as this decision (Goal-2).
- Hand-editing live `.agents/skills/` outside staging copy.

## Proposal (G-PROPOSE)

- **Change class:** C
- **Nouns / verbs / goals touched:** interview working set; Goal registry; Planit produce D-list; upgrade refuse. No domain noun field writes.
- **Adjectives that must hold:** default-closed gates; empty D array is MET; missing D is NOT_MET; `blocks-execute` defaults on; packet required keys unchanged.
- **Non-goals:** `/release` front door; free-prompt intercept; tag v0.10.0.
- **Tests:** `tools/fitness-planit-d-list.py`; `tools/fitness-goal-md.py`; `tools/fitness-gcarr-board.py`; `tools/assert-planit-d-list-missing-fails.py`; `tools/assert-goal-md-blocks-execute-fails.py`; `tools/assert-upgrade-midflight-fails.py`; `tools/validate-interview-packet.py` on historical packets.
- **Impact:** hub and adopters; interview and Planit skills (Planit live bytes only after signed activate).
