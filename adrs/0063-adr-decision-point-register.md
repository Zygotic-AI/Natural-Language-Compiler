# ADR 0063 — One in-force owner per decision; Implements scan

- Status: Proposed
- Date: 2026-11-27
- Revision: 2
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc
- Decision-point: adr-decision-point-register
- Version class of this change: **minor** (new policy; not a published-contract break)

## Context

Name uniqueness on `Decision-point:` missed two owners of one decision when the names differed (hub comparison base) or the second owner was not an ADR (RCA standard). "One decision point" means one in-force decision, not one header string.

## Decision

1. **One in-force decision.** Each current ADR owns one decision. Parts of the same decision stay together. Separate decisions are split out or become pointers.
2. **Catalog from headers.** `integrity/adr-decision-points.json` is rewritten from current `adrs/NNNN-*.md` headers. It is not hand-kept law. A current ADR without `Decision-point:` fails.
3. **Overlap fails.** Two current ADRs with the same decision-point name fail. Synthetic `ADR-NNNN` names are not a skip.
4. **Implements.** Every enforcement file in `tools/`, skills, copied-in standards, and `.github/` that enforces a decision carries `# nlc:decision-point=<name>` or `Implements: <name>` matching the catalog. A `.github/workflows/*.yml` file without that tag fails. A token for a name not in the catalog fails.
5. **Known-bads** prove the check: duplicate names; untagged workflow; RCA procedure that restates depth instead of pointing at ADR 0025; merge-base not using the last-release function (ADR 0066).

## Lifecycle walkthrough (create, change, sign, ingest, rotate, first bootstrap)

### Create
New ADR adds `Decision-point:`. Enforcement files in the same change add Implements. `fitness-adr-decision-point-register.py --write` rewrites the catalog.

### Change
Rewrite the current ADR (history copy if Accepted, ADR 0059). Update Implements tokens in the same change.

### Sign
Owner signing batch. Unsigned Proposed records do not bind as Accepted.

### Ingest
The overlap fitness is the ingest path. Unsigned catalog drift is NOT_MET.

### Rotate
Not a key. Changing the scan roots is a revision of this ADR.

### First bootstrap
This revision replaces name-only uniqueness. Known-bads land in the same change.

## Consequences

- `tools/fitness-adr-decision-point-register.py` is the overlap check.
- Other ADRs point here; they do not copy the overlap rule.

## Rejected

- Skipping `ADR-NNNN` synthetic names.
- Scanning only ADR headers.
- Treating "fewest documents" as a rule.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Tests:** `tools/fitness-adr-decision-point-register.py`; `tools/assert-adr-decision-point-overlap-fails.py`; `tools/assert-workflow-implements-fails.py`; `tools/assert-rca-depth-second-owner-fails.py`.
- **Impact:** two owners of one decision cannot land.
