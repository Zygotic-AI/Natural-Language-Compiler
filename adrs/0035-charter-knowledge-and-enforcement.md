# ADR 0035 — Charter knowledge and enforcement (R20–R25, R32–R33)

- Status: Proposed
- Date: 2026-11-27
- Revision: 3
- Deciders: Human manager
- Class: A (charter shape)
- Corpus: nlc
- Decision-point: charter-r20-charter-contracts-code-agree
- Ratifies: R20

## Context

Knowledge/drift and enforcement locality rules were bare charter + binders. R26 is retired; branding and zero-variance live in [ADR 0001](0001-zero-variance-integrity.md) and [ADR 0067](0067-zero-variance-actions.md)–[ADR 0072](0072-promote-only-when-bindable.md).

## Decision

R21–R25, R32, R33 live in [ADR 0092](0092-charter-r21-generated-impact.md)–[ADR 0098](0098-charter-r33-no-escape-hatch-mutation.md).
This file keeps **R20** only.


**R20.** The charter, contracts, and code must agree. If they disagree, the build fails. Code does not win by existing. Spec does not win by being newer. They must be reconciled in the same change.

## Consequences

- Backlog marks R20 ratified by this ADR.
- Binders unchanged.

## Rejected

- Soft-failing enforcement for “temporary” escapes.
