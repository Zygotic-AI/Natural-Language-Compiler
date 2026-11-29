# ADR 0103 — Mandate inheritance

- Status: Proposed
- Date: 2026-11-28
- Revision: 1
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc
- Decision-point: mandate-inheritance
- Split-from: 0055
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Split from a parent record so this file owns one in-force decision (ADR 0063). Unsigned until the owner's signing batch.

## Decision

derive-mandated-paths.py is the one derived list of mandated paths. Touching a listed path without moving its pins in the same change is a produce-time refuse. A regenerated-but-unsigned manifest is INCOMPLETE produce, not a finished step. Identity on `.nlc/planit-change-evidence.json` is the Planit skill path and hash fields ([ADR 0107](0107-check-tests-exactly-its-claim.md)), not every byte of the file.

## Consequences

- Pointers in the parent ADR replace the split-out text.
- Gates named in the parent stay the binders unless this record names a new one.

## Rejected

- Leaving this decision as a numbered item on another current ADR.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/fitness-charter-r-id-adr.py` when this file ratifies an R-id.
- **Impact:** one owner for this decision.
