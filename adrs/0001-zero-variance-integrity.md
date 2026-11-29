# [ADR](../docs/TERMS.md#adr) 0001 — [Zero-variance](../docs/TERMS.md#zero-variance) [integrity](../docs/TERMS.md#integrity) for [Boundary-Based Programming](../docs/TERMS.md#bbp)

- Status: Accepted
- Revision: 2
- Ratifies: R34
- Decision-point: stand-alone-bbp-branding
- Date: 2026-09-04
- Deciders: owner

## Context

ADRs alone do not keep a practice honest. The [BBP](../docs/TERMS.md#bbp) [hub](../docs/TERMS.md#hub) must stand alone (own branding, own artifacts). Every [requirement](../docs/TERMS.md#requirement) and every prescribed [action](../docs/TERMS.md#action) must be auditable with a binary outcome. Unbound requirements and wish-level rules are defects, not backlog flavor.

## Decision

**Stand-alone branding.** [BBP](../docs/TERMS.md#bbp) owns its names, packages, and paths. External systems may be studied. If a shape is useful, copy and re/unbrand it into this repo. Do not import foreign brand packages or leave foreign brand names in [BBP](../docs/TERMS.md#bbp) artifacts.

Zero variance, hard gates, hard boundaries, binary audits, unbound-matrix failure, and promote-only-when-bindable live in [ADR 0067](0067-zero-variance-actions.md)–[ADR 0072](0072-promote-only-when-bindable.md).

## Consequences

- [Charter](../docs/TERMS.md#charter) gains confirmable rules for practice [integrity](../docs/TERMS.md#integrity) (see §5.8).
- `integrity/binding-matrix` becomes mandatory SSOT for [requirement](../docs/TERMS.md#requirement) → [audit](../docs/TERMS.md#audit) → binder.
- Tools and [confirmer](../docs/TERMS.md#confirmer) packs must emit PASS/FAIL with evidence pointers; “looks good” is not an outcome.
- Wish-level prose stays in `theory/` until bindable.

## Rejected

- Importing foreign-branded packages as dependencies of [BBP](../docs/TERMS.md#bbp) [integrity](../docs/TERMS.md#integrity).
- Tolerating unbound [charter](../docs/TERMS.md#charter) rules as “aspirational.”
- Soft/warn-only gates as satisfaction of a hard [gate](../docs/TERMS.md#gate).
