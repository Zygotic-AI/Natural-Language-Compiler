# ADR 0031 — Charter ratification program

- Status: Accepted
- Revision: 2
- Decision-point: charter-ratification-program
- Date: 2026-09-23
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc

## Context

Charter **R** rules are in force via the [binding matrix](../docs/TERMS.md#binding-matrix), but many still lack a named [ADR](../docs/TERMS.md#adr) decision trail (Evaluate-NLC A1). Binding alone is not ratification of the *decision* that the rule exists in that form. New **R** ids must not appear without a binder (R27).

## Decision

1. **Every published charter R-id has exactly one ratifying ADR.** An ADR that ratifies an R-id names exactly that one R-id (`Ratifies: R12`). ADRs that do not ratify an R-id are exempt (D.3).
2. **Backlog SSOT:** [`integrity/charter-ratify-backlog.json`](../integrity/charter-ratify-backlog.json) lists each published R id and its covering ADR. R26 is retired and must not appear.
3. **No new R id** without a binder and a backlog row pointing at its one ratifying ADR (or an explicit parked gap row).
4. **Two-way check:** `tools/fitness-charter-r-id-adr.py` fails when a published R-id has zero or many ratifying ADRs, or when a ratifying ADR lists more than one R-id. There is no wording-drift check; the charter remains the source of R text.

## Consequences

- R-id owners are the split ADRs (0032 keeps R1; 0033 keeps R9; 0034 keeps R13; 0035 keeps R20; 0001 keeps branding as R34; 0067–0072 hold R35 and R30–R31 / R27–R29).
- Process/belief layers already named: [ADR 0024](0024-nlc-factory-spine.md), [ADR 0025](0025-belief-no-blame-climb.md).
- FINDINGS A1 retargets to “backlog remains” until `open` is empty.

## Rejected

- Claiming A1 complete while backlog still has `open` rows.
- One mega-ADR that only re-quotes the entire charter without cluster decisions.
- Minting new R ids in this program ADR.
