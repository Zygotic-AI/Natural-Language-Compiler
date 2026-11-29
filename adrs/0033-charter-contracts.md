# ADR 0033 — Charter contracts (R9–R12)

- Status: Accepted
- Decision-point: charter-r9-goal-entrypoint-contracts
- Revision: 2
- Date: 2026-09-23
- Deciders: Human manager
- Class: A (charter shape)
- Corpus: bba
- Ratifies: R9

## Context

Contract presence, identity, and versioning were charter-only with binders; R12 breaking-change noise overlaps [ADR 0006](0006-contract-change-notice.md) but R9–R11 lacked a ratifying ADR.

## Decision

R10–R12 live in [ADR 0083](0083-charter-r10-noun-verb-contracts.md)–[ADR 0085](0085-charter-r12-contracts-versioned.md).
This file keeps **R9** only.


**R9.** Every public goal entrypoint has an input contract and an output contract.

## Consequences

- Backlog marks R9 ratified by this ADR. R12 loudness stays [ADR 0006](0006-contract-change-notice.md).
- Binders unchanged.

## Rejected

- Duplicate independent field definitions across contracts.
