# ADR 0104 — No required model or agent provider

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc
- Decision-point: no-required-model
- Split-from: 0058
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Split from a parent record so this file owns one in-force decision (ADR 0063). Unsigned until the owner's signing batch.

## Decision

NLC does not name a required model, agent host, or harness. If a commonly used model or harness cannot meet a reasonable compile expectation, the first move is to change NLC.

## Consequences

- Pointers in the parent ADR replace the split-out text.
- Gates named in the parent stay the binders unless this record names a new one.

## Rejected

- Leaving this decision as a numbered item on another current ADR.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/fitness-charter-r-id-adr.py` when this file ratifies an R-id.
- **Impact:** one owner for this decision.
