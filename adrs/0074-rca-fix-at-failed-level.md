# ADR 0074 — RCA fix at the failed level

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc
- Decision-point: rca-fix-at-failed-level
- Split-from: 0025
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Split from a parent record so this file owns one in-force decision (ADR 0063). Unsigned until the owner's signing batch.

## Decision

The fix is judged against the area's written target (pinned by path and sha256), lands at or above the failed level, and retires what it replaces: it adds no more rules, checks or state holders than it retires, unless the owner signs an exception. A closed RCA that does not, or that never touches a belief, principle, ADR, rule, or gate, is incomplete.

## Consequences

- Pointers in the parent ADR replace the split-out text.
- Gates named in the parent stay the binders unless this record names a new one.

## Rejected

- Leaving this decision as a numbered item on another current ADR.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/fitness-charter-r-id-adr.py` when this file ratifies an R-id.
- **Impact:** one owner for this decision.
