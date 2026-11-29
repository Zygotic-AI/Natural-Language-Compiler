# ADR 0077 — Charter R3

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: A (charter shape)
- Corpus: bba
- Decision-point: charter-r3-no-glue-on-convenient-noun
- Ratifies: R3
- Split-from: 0032
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Split from a parent record so this file owns one in-force decision (ADR 0063). Unsigned until the owner's signing batch.

## Decision

Cross-noun work does not get glued onto the most convenient noun. allocatePaymentToInvoices is a goal, or a PaymentAllocation noun if it has its own adjectives. It is not Invoice.allocateAcrossFriends.

## Consequences

- Pointers in the parent ADR replace the split-out text.
- Gates named in the parent stay the binders unless this record names a new one.

## Rejected

- Leaving this decision as a numbered item on another current ADR.

## Proposal (G-PROPOSE)

- **Change class:** A
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/fitness-charter-r-id-adr.py` when this file ratifies an R-id.
- **Impact:** one owner for this decision.
