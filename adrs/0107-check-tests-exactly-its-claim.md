# ADR 0107 — Check tests exactly its claim

- Status: Proposed
- Date: 2026-11-29
- Revision: 1
- Deciders: Human manager
- Class: A (charter shape)
- Corpus: nlc
- Decision-point: check-tests-exactly-its-claim
- Ratifies: R36
- Version class of this change: **minor** (new charter requirement; not a published-contract break)

## Context

The mandate-inheritance check pinned `.nlc/planit-change-evidence.json` as a whole file under the Planit identity pin. Regenerating that file for a new `source_tree_sha256` (the hash of the rest of the tree) then demanded that `integrity/planit-skill-registry.json` move, even when `planit_skill_path` and `planit_skill_sha256` still matched the registry and the skill bytes. The check tested more than it claimed. Options that unpinned the evidence file, moved `source_tree_sha256` off it, or treated a matching registry as already moved were not chosen.

## Decision

A check must test exactly what it claims, no more and no less; a failing gate is first checked against its own claim before anything else is changed to satisfy it.

The Planit identity claim on `.nlc/planit-change-evidence.json` remains in force (ADR 0103). That claim is the fields `planit_skill_path` and `planit_skill_sha256`: they must equal the registry `canonical_path` and `content_sha256`, and the registry must match the skill bytes. A change to `source_tree_sha256` alone does not require the registry to move. The identity pin is not removed, unpinned, or narrowed.

## Lifecycle walkthrough (create, change, sign, ingest, rotate, first bootstrap)

### Create
`pin_move_errors` in `tools/nouns/mandated_paths/mandated_paths.py` compares those two evidence fields to the registry and still requires the registry to match the skill bytes. Known-bads: evidence hash mismatch fails; source-tree-only change passes; skill bytes without a registry move fail.

### Change
Edit `evidence_identity_errors` / `pin_move_errors`. A second identity claim for the same evidence file is a defect (ADR 0063).

### Sign
Owner signs this ADR in the signing batch. No per-tool signature (ADR 0055 / 0061).

### Ingest
`tools/fitness-mandate-inheritance.py` loads on the next gate run.

### Rotate
Not a key. Changing what the identity fields are is a new revision of this ADR.

### First bootstrap
This landing is the first bootstrap of the field-level evidence identity check. The pin kind on the path does not change.

## Consequences

- Mandate inheritance still lists `.nlc/planit-change-evidence.json` as `identity_registry`.
- `tools/fitness-planit-identity.py --record` may rewrite `source_tree_sha256` without moving the registry when Planit identity is unchanged.
- A generic overlap scanner that flags “claim is a field, pin is the whole file” is not built here: it is not deterministic without a catalog of field claims. That detector remains a GCAR.

## Rejected

- Unpinning `.nlc/planit-change-evidence.json`.
- Moving `source_tree_sha256` off the evidence file.
- Treating a matching registry as already moved so a whole-file pin would pass.
- Rewording the principle sentence.

## Proposal (G-PROPOSE)

- **Change class:** A
- **Tests:** `tools/fitness-mandate-inheritance.py`; `tools/assert-evidence-identity-sha-mismatch-fails.py`; `tools/assert-evidence-source-tree-only-passes.py`; `tools/assert-skill-bytes-without-registry-fails.py`; `tools/fitness-charter-r-id-adr.py`.
- **Impact:** one owner for this decision; one R-id (R36).
