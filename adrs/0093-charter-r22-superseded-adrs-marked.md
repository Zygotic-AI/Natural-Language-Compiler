# ADR 0093 — Charter R22

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: A (charter shape)
- Corpus: nlc
- Decision-point: charter-r22-superseded-adrs-marked
- Ratifies: R22
- Split-from: 0035
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Split from a parent record so this file owns one in-force decision (ADR 0063). Unsigned until the owner's signing batch.

## Decision

ADRs that are superseded are marked superseded, not deleted. The trail is part of integrity. History copy/move is ADR 0059.

## Consequences

- Pointers in the parent ADR replace the split-out text.
- Gates named in the parent stay the binders unless this record names a new one.

## Rejected

- Leaving this decision as a numbered item on another current ADR.

## Proposal (G-PROPOSE)

- **Change class:** A
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/fitness-charter-r-id-adr.py` when this file ratifies an R-id.
- **Impact:** one owner for this decision.
