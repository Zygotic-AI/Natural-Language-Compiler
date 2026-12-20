# [ADR](../docs/TERMS.md#adr) 0012 — Halt when a binding constraint is not uniquely resolved

- Status: Accepted
- Date: 2026-12-20
- Revision: 3
- Deciders: Human manager
- Class: F (process)
- Decision-point: constraint-conflict-halt
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Adopted if/thens can overlap on the same tagged primitive. Not every overlap is a conflict. Real conflicts appear when two adopted obligations on the **same match** cannot both hold.

Revision 1 auto-won by precedence tier and rank. Revision 2 halted on conflict and named gap and ambiguity in prose, but Decision 1 still said “when two constraints conflict.” Listing every future halt reason is not a finite job. Missing interview fields are already a Planit / [ADR 0108](0108-interview-working-set-gcarr-goals.md) stop, not this ADR.

## Decision

1. **Halt.** When a **binding constraint** is not uniquely resolved, work stops. Resolving it is the only allowed action. The agent does not invent the resolution. A binding constraint is charter, an ADR, an adopted rule, or an accepted fact the next action must obey. Tiers in [`integrity/adr-precedence.json`](../integrity/adr-precedence.json) and `precedence_rank` may be shown as a proposed winner. They do not settle it.

2. **Members today.** Gap, conflict, ambiguity, and an open risk until the human accepts the risk or accepts a mitigation. Not only “two adopted rules conflict.”

3. **Open list.** A new member need not be named here first. It qualifies iff all three hold: it is about a binding constraint; the next action that applies that constraint cannot complete without a human resolution; the agent cannot lawfully invent that resolution.

4. **False stop.** If we halted on something that fails those tests, update this ADR (drop the false stop, or fix the criteria).

5. **Tool writes the SSOT.** After the human names the pair and the winner, `python3 tools/nlc-precedence-override.py` writes [`integrity/precedence-overrides.json`](../integrity/precedence-overrides.json). Agents do not hand-edit that file as law.

6. **Notes follow.** The same resolution is noted on the ADR, the extracts, and the codified constraints. Compile **reads the notes**. The winner binds. The loser stays in the tree marked `overridden` (non-binding).

7. **Cross-lineage included.** Two active ADRs from different lineages that conflict halt the same way.

8. **Adopt-time gate.** `python3 tools/check-rule-adoption.py <rules-file>` runs before rules are marked in force. A conflict with no override is `ADOPTION:NOT_MET` and names both ids. Emit-time application is unchanged ([ADR 0007](0007-tags-primitives-reduced-adrs.md)).

9. **What a constraint is** is [ADR 0062](0062-constraint-stack.md). This ADR does not redefine the stack.

## Known-bad

Two adopted rules, same match, `must` vs `forbid`, different `precedence_tier`. Revision 1 would auto-win. This revision must `ADOPTION:NOT_MET` until an override exists. Fixture: `examples/rule-adoption-tier-diff/`.

A missing interview field that is not a binding constraint is **not** a halt under this ADR (that stop is [ADR 0108](0108-interview-working-set-gcarr-goals.md)). Treating it as an 0012 halt is a false stop.

## Consequences

- [`docs/USE-CASES.md`](../docs/USE-CASES.md) [UC14](../docs/TERMS.md#uc14) stays a true conflict example.
- [`tools/check-rule-adoption.py`](../tools/check-rule-adoption.py) no longer returns a silent winner from tier or rank.
- Agents may name a new halt member that meets Decision 3 without a prior list edit. False stops update this file.

## Rejected

- Automatic tier or rank resolution.
- Prompt negotiation at emit time.
- Deleting the losing constraint.
- Spending the rest of the practice listing every future halt reason.
- Using this ADR to halt on every incomplete interview field (that is 0108).

## Proposal (G-PROPOSE)

- **Change class:** F
- **Nouns / verbs / goals touched:** `check_rule_adoption`; override writer. After accept: compile reads constraint notes.
- **Adjectives that must hold:** a tier-differing conflict without an override is NOT_MET; a missing interview field is not an 0012 halt.
- **Non-goals:** constraint stack (0062); verb set (0028); interview GCARR (0108).
- **Tests:** `tools/assert-rule-adoption-conflicts-fails.py`; `tools/assert-rule-adoption-tier-diff-fails.py`.
- **Impact:** halt on unresolved binding constraints; open membership with tests; false stops amend this ADR.
