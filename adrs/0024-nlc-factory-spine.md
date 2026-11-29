# [ADR](../docs/TERMS.md#adr) 0024 — [NLC](../docs/TERMS.md#nlc) factory spine

- Status: Proposed
- Date: 2026-11-27
- Revision: 3
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc
- Decision-point: nlc-factory-spine

## Context

[BBA](../docs/TERMS.md#bba) is the emit *shape* (what the factory may build). [NLC](../docs/TERMS.md#nlc) is how the factory runs. Mixing them hid the product: the process.

Unbound prose is not a [rule](../docs/TERMS.md#rule). [Emit](../docs/TERMS.md#compiler) must not invent applicability. Applicability is decided on [actions](../docs/TERMS.md#action), then [audited](../docs/TERMS.md#audit), then gated.

## Decision

1. Two corpora — [ADR 0105](0105-two-rule-corpora.md).
2. Bind or remove — [ADR 0106](0106-bind-or-remove-published-rule.md).
3. A **[rule](../docs/TERMS.md#rule)** is an adopted if/then: **condition** (`if`) + **obligation** (`then`) + **[gate](../docs/TERMS.md#gate)**.
4. **Pipeline**
   1. Plan
   2. Atomic [actions](../docs/TERMS.md#action) — each [gated](../docs/TERMS.md#gate) and validated against the plan
   3. Bind [ADRs](../docs/TERMS.md#adr) to those actions
   4. Reverse [audit](../docs/TERMS.md#audit) — every applicable ADR is bound to an action
   5. Emit — artifact + JSON manifest (schema predefined on the emit; unused fields = `na`; decision trace + thought anchors)
   6. [Audit](../docs/TERMS.md#audit) the emit — every emit has an audit
   7. [Gates](../docs/TERMS.md#gate) of the ADRs bound to that action — [default-closed](../docs/TERMS.md#default-closed), immediately after emit
5. Emit does **not** select [rules](../docs/TERMS.md#rule) from corpora. Selection is plan → actions → ADR bindings → reverse audit.
6. Corpus tags for R / C / P ids — [ADR 0105](0105-two-rule-corpora.md).

## Consequences

- v1 binder: [`tools/fitness-adr-0024-binder.py`](../tools/fitness-adr-0024-binder.py) — spine files exist; corpus map covers published R/C/P; rules file lists NLC-0024-* ids.
- Pipeline steps 2, 4, and 5–6 are machine-enforced by ADR 0026: [`tools/nlc-action-plan-gate.py`](../tools/nlc-action-plan-gate.py), [`tools/nlc-reverse-audit.py`](../tools/nlc-reverse-audit.py), [`tools/nlc-emit-manifest-enforce.py`](../tools/nlc-emit-manifest-enforce.py).
- Remaining expansion: X4 hub BBA interiors, X5 full emit-audit runner.
- [`docs/ADR-ENFORCEMENT.md`](../docs/ADR-ENFORCEMENT.md) row 0024.

## Rejected

- Emit scans both corpora for applicable rules.
- BBA as the load-bearing architecture of NLC.
- Two ADR directories.
- Unbound “should” left in Charter/README as a live [rule](../docs/TERMS.md#rule).

## Related

- [ADR 0004](0004-produce-fitness-handoff.md) — default-closed handoff
- [ADR 0005](0005-ssot-exit-evidence.md) — produce package evidence
- [ADR 0010](0010-gate-after-every-generate.md) — gate after generate
- [ADR 0023](0023-rule-instance-trace-and-instant-audit-scope.md) — rule receipts
- [ADR 0026](0026-promote-x1-x3-runners.md) — promoted X1–X3 to law
