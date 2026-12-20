# [Audit](../../docs/TERMS.md#audit) A-S9: Interview working set / GCARR / Goal MD / D-list

## [Rule](../../docs/TERMS.md#rule)

**S9.** Interview working folders, GCARR boards, Goal MD files, and Planit D-lists are gated. Empty D array is [MET](../../docs/TERMS.md#met). Missing D file is not [MET](../../docs/TERMS.md#met). `blocks-execute` defaults on. Packet remains a UC1 receipt.

## [Audit](../../docs/TERMS.md#audit) criteria

**[Met](../../docs/TERMS.md#met)** iff:

1. `tools/fitness-planit-d-list.py` returns `RESULT:MET` on the hub produce and on an empty-array specimen.
2. `tools/assert-planit-d-list-missing-fails.py` returns `ASSERT:PASS`.
3. `tools/fitness-goal-md.py` and `tools/fitness-gcarr-board.py` return `RESULT:MET` on valid specimens and `RESULT:NOT_MET` on the known-bads in this change.

**Not [met](../../docs/TERMS.md#met)** otherwise.

## Evidence

- `.nlc/pipeline/interview-gcarr-goal1/d-list.json`
- `integrity/schemas/planit-d-list.schema.json`
- [ADR 0108](../../adrs/0108-interview-working-set-gcarr-goals.md)

## Related

- [ADR 0108](../../adrs/0108-interview-working-set-gcarr-goals.md)
