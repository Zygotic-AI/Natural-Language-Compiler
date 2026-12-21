# ADRs

Architecture Decision Records for this practice and for example systems that need recorded decisions.

Naming: `NNNN-short-slug.md`. Current law lives here. Previous bytes live in [`history/`](history/). Revoked, superseded, and rejected records are moved there (charter R22, [ADR 0059](0059-adr-revision-and-history.md)).

Deciders are role names (CG-R4). Who holds a role is attribution (`CONTRIBUTORS.md`), not ADR Deciders text.

| [ADR](../docs/TERMS.md#adr) | Title | Status |
|-----|-------|--------|
| [`0001-zero-variance-integrity.md`](0001-zero-variance-integrity.md) | [Zero-variance](../docs/TERMS.md#zero-variance) [integrity](../docs/TERMS.md#integrity), [binding matrix](../docs/TERMS.md#binding-matrix), binary audits | Accepted |
| [`0002-p2-scope.md`](0002-p2-scope.md) | Scope of P2 | Accepted |
| [`0003-systems-extension-agent-nouns.md`](0003-systems-extension-agent-nouns.md) | Systems extension: [agent nouns](../docs/TERMS.md#agent-noun) | Accepted |
| [`0004-produce-fitness-handoff.md`](0004-produce-fitness-handoff.md) | Produce→fitness [handoff](../docs/TERMS.md#handoff) [default-closed](../docs/TERMS.md#default-closed) | Accepted |
| [`0005-ssot-exit-evidence.md`](0005-ssot-exit-evidence.md) | [SSOT exit evidence](../docs/TERMS.md#ssot-exit-evidence) in produce packages | Accepted |
| [`0006-contract-change-notice.md`](0006-contract-change-notice.md) | How loud a published-contract change is | Accepted |
| [`0007-tags-primitives-reduced-adrs.md`](0007-tags-primitives-reduced-adrs.md) | Tags, primitives, reduced ADRs | Proposed |
| [`0008-no-noun-inheritance.md`](0008-no-noun-inheritance.md) | Nouns do not inherit nouns | Accepted |
| [`0009-primitive-interior-functions.md`](0009-primitive-interior-functions.md) | Primitives are interior functions | Accepted |
| [`0010-gate-after-every-generate.md`](0010-gate-after-every-generate.md) | [Gate](../docs/TERMS.md#gate) immediately after every generate | Accepted |
| [`0011-natural-language-coding-naming.md`](0011-natural-language-coding-naming.md) | [NLC](../docs/TERMS.md#nlc) product naming (compiler vs compiled system) | Proposed |
| [`0012-rule-adoption-conflicts.md`](0012-rule-adoption-conflicts.md) | Halt when a binding constraint is not uniquely resolved | Accepted |
| [`0013-requirements-preflight.md`](0013-requirements-preflight.md) | Requirements checked at entry; list all missing | Accepted |
| [`0014-semver-upgrade-steps-and-noop-migrations.md`](0014-semver-upgrade-steps-and-noop-migrations.md) | Semver upgrade chain; explicit noop migrations and UPGRADE:* logs | Accepted |
| [`0015-distribution-lock-and-version-store.md`](0015-distribution-lock-and-version-store.md) | [Version store](../docs/TERMS.md#version-store), `.nlc/lock.json`, tarball install, two layouts | Accepted |
| [`0016-hub-carries-no-product-requirements.md`](0016-hub-carries-no-product-requirements.md) | [Hub](../docs/TERMS.md#hub) has no built-in compliance; [UC19](../docs/TERMS.md#uc19) retired; packs v0.2 | Accepted |
| [`0017-human-command-surface.md`](0017-human-command-surface.md) | Human surface: jargon-free UX, menu/order, agent bridge (all adopters paths) | Accepted |
| [`0018-human-cli-interview-on-gap.md`](0018-human-cli-interview-on-gap.md) | [Interview](../docs/TERMS.md#interview) on gap/failure for all human surfaces (scripts, tools, prompts) | Accepted |
| [`0019-guided-orchestration.md`](0019-guided-orchestration.md) | Guided flow: queue is a scan of document headers | Proposed |
| [`0020-human-vs-agent-commands.md`](0020-human-vs-agent-commands.md) | Human shell vs agent-invoked tools (requirements/build) | Accepted |
| [`0021-verify-fast-and-deep.md`](0021-verify-fast-and-deep.md) | `./nlc verify` packet then fingerprints; `verify-deep`; `/verify` skill | Accepted |
| [`0022-hub-release-fail-early.md`](history/0022-hub-release-fail-early-1.md) | `./release` preflight, notes [gate](../docs/TERMS.md#gate) before [verify](../docs/TERMS.md#verify), [tag](../docs/TERMS.md#tag) baseline | Superseded by 0061 |
| [`0023-rule-instance-trace-and-instant-audit-scope.md`](0023-rule-instance-trace-and-instant-audit-scope.md) | [Compiler](../docs/TERMS.md#compiler) [rule](../docs/TERMS.md#rule) receipts, instant [audit](../docs/TERMS.md#audit) scope (prescribed path only) | Accepted |
| [`0024-nlc-factory-spine.md`](0024-nlc-factory-spine.md) | [NLC](../docs/TERMS.md#nlc) factory spine: corpora, bind-or-remove, action bind, emit audit | Proposed |
| [`0025-belief-no-blame-climb.md`](0025-belief-no-blame-climb.md) | Belief: no blame, climb upstream, buck stops here | Accepted |
| [`0026-promote-x1-x3-runners.md`](0026-promote-x1-x3-runners.md) | Promote X1–X3 expansion runners to law | Accepted |
| [`0027-emit-from-prose.md`](0027-emit-from-prose.md) | Emit-from-prose compiler: constrained plan → plan/audit/manifest JSON | Accepted |
| [`0028-closed-atomic-verb-set-and-policy-adr-lineage.md`](0028-closed-atomic-verb-set-and-policy-adr-lineage.md) | Closed atomic verb set (hub baseline, adopter extends) | Proposed |
| [`0029-adr-lineage-active-set-and-bind-snapshot.md`](0029-adr-lineage-active-set-and-bind-snapshot.md) | ADR lineage; ACTIVE/CATALOG/INDEX split; bind snapshot | Proposed |
| [`0030-pipeline-wiring.md`](0030-pipeline-wiring.md) | Sequence X1/X2/X3/X5/X6 around every emit via `nlc-pipeline-wire.py` | Accepted |
| [`0031-charter-ratification-program.md`](0031-charter-ratification-program.md) | Charter ratification program; backlog SSOT | Accepted |
| [`0032-charter-ownership-and-mutation.md`](0032-charter-ownership-and-mutation.md) | Ratify R1–R8 ownership and mutation | Accepted |
| [`0033-charter-contracts.md`](0033-charter-contracts.md) | Ratify R9–R12 contracts | Accepted |
| [`0034-charter-goal-shape-and-composition.md`](0034-charter-goal-shape-and-composition.md) | Ratify R13–R19 goal shape and composition | Accepted |
| [`0035-charter-knowledge-and-enforcement.md`](0035-charter-knowledge-and-enforcement.md) | Ratify R20–R25, R32–R33 knowledge and enforcement | Proposed |
| [`0036-inference-only-human-surface.md`](0036-inference-only-human-surface.md) | Humans write goals, requirements, and knowledge domains | Proposed |
| [`0037-charter-non-r-surfaces.md`](0037-charter-non-r-surfaces.md) | Ratify charter §6 / §16 via existing ADR cluster (A1 non-R close) | Accepted |
| [`0038-no-memory-in-process.md`](0038-no-memory-in-process.md) | Memory is not a process step; encode gates or TODO | Accepted |
| [`0039-single-command-human-surfaces.md`](0039-single-command-human-surfaces.md) | One command per step (e.g. `./release validate`) | Proposed |
| [`0040-process-preflight-remediation.md`](0040-process-preflight-remediation.md) | Preflight all known errors; exit early with remediation | Accepted |
| [`0041-product-completion-scope.md`](0041-product-completion-scope.md) | Product completion scope SSOT; hub pack registry v1 | Accepted |
| [`0042-rule-ir-hub-product-boundary.md`](0042-rule-ir-hub-product-boundary.md) | Rule IR v1 product vs semantic expansion | Accepted |
| [`0043-uc14-composable-adopt-boundary.md`](0043-uc14-composable-adopt-boundary.md) | UC14 adopt-time composable v1 | Accepted |
| [`0044-hub-release-production-trunk.md`](0044-hub-release-production-trunk.md) | Production trunk: unreleased work stays off `main` | Proposed |
| [`0045-hub-release-identity.md`](history/0045-hub-release-identity-1.md) | One release identity, one planner action | Superseded by 0061 |
| [`history/0046-repository-planit-identity-1.md`](history/0046-repository-planit-identity-1.md) | This repository's Planit skill is the one that plans | Rejected |
| [`history/0047-adr-approval-receipts-1.md`](history/0047-adr-approval-receipts-1.md) | Active ADR approval is a hash receipt | Superseded |
| [`0048-executable-shape.md`](0048-executable-shape.md) | Every executable file has one Boundary-Based shape | Proposed |
| [`0049-release-planner-owns-stops.md`](history/0049-release-planner-owns-stops-1.md) | Release planner owns every intentional stop | Superseded by 0061 |
| [`0050-evidence-identity-content-not-history.md`](0050-evidence-identity-content-not-history.md) | Evidence binds to content fingerprints, not commit ids | Accepted |
| [`0051-hub-own-produce-principles.md`](0051-hub-own-produce-principles.md) | Hub-own produce principles (SG1–SG3) | Proposed |
| [`0052-owner-openpgp-ratification-amends-0051.md`](0052-owner-openpgp-ratification-amends-0051.md) | Owner OpenPGP sidecar format; one signature per ADR | Proposed |
| [`history/0053-0051-0052-text-retrofit-1.md`](history/0053-0051-0052-text-retrofit-1.md) | Text retrofit for stale 0051/0052 sentences | Rejected |
| [`0054-published-skill-author-contract.md`](0054-published-skill-author-contract.md) | Published-skill author contract (one checklist, pre-release and post-install) | Accepted |
| [`0055-staged-activation-of-gate-machinery.md`](0055-staged-activation-of-gate-machinery.md) | Staged activation of gate machinery | Proposed |
| [`0056-per-file-adr-detached-signatures.md`](history/0056-per-file-adr-detached-signatures-1.md) | Per-file detached owner signatures for ADRs; manifest stays single-signed | Superseded by 0061 |
| [`0057-tag-time-checker-digest.md`](0057-tag-time-checker-digest.md) | One tag-time signature over the checker digest; branch suite does not require armor | Proposed |
| [`0058-harness-and-model-agnostic.md`](0058-harness-and-model-agnostic.md) | Harness- and model-agnostic | Accepted |
| [`0059-adr-revision-and-history.md`](0059-adr-revision-and-history.md) | ADR revision and history | Proposed |
| [`0060-install-scope-and-path-dispatch.md`](0060-install-scope-and-path-dispatch.md) | Install scope (global or local) and PATH dispatch | Accepted |
| [`0061-release-in-seven-steps.md`](0061-release-in-seven-steps.md) | Release readiness checklist | Proposed |
| [`0062-constraint-stack.md`](0062-constraint-stack.md) | Constraint stack: intake → extract → codified if/then | Proposed |
| [`0063-adr-decision-point-register.md`](0063-adr-decision-point-register.md) | One named decision point per ADR; overlap fails | Proposed |
| [`0064-lifecycle-state-in-document-header.md`](0064-lifecycle-state-in-document-header.md) | Lifecycle state lives in the document header | Proposed |
| [`0065-type-dependency-and-upward-walk.md`](0065-type-dependency-and-upward-walk.md) | Type-dependency file and upward fingerprint walk | Proposed |
| [`0066-last-release-comparison-base.md`](0066-last-release-comparison-base.md) | Last-release comparison base | Proposed |
| [`0067-zero-variance-actions.md`](0067-zero-variance-actions.md) | Zero variance | Proposed |
| [`0068-hard-gates-complete-incomplete.md`](0068-hard-gates-complete-incomplete.md) | Hard gates | Proposed |
| [`0069-hard-boundary-io.md`](0069-hard-boundary-io.md) | Hard boundary I/O | Proposed |
| [`0070-binary-requirement-audits.md`](0070-binary-requirement-audits.md) | Binary requirement audits | Proposed |
| [`0071-binding-matrix-unbound-fails.md`](0071-binding-matrix-unbound-fails.md) | Binding matrix unbound fails | Proposed |
| [`0072-promote-only-when-bindable.md`](0072-promote-only-when-bindable.md) | Promote only when bindable | Proposed |
| [`0073-rca-no-blame.md`](0073-rca-no-blame.md) | RCA names a process, not a person | Proposed |
| [`0074-rca-fix-at-failed-level.md`](0074-rca-fix-at-failed-level.md) | RCA fix at the failed level | Proposed |
| [`0075-rca-patch-emit-is-defect.md`](0075-rca-patch-emit-is-defect.md) | Patching emit without process change is a defect | Proposed |
| [`0076-charter-r2-cross-noun-is-goal.md`](0076-charter-r2-cross-noun-is-goal.md) | Charter R2 | Proposed |
| [`0077-charter-r3-no-glue-on-convenient-noun.md`](0077-charter-r3-no-glue-on-convenient-noun.md) | Charter R3 | Proposed |
| [`0078-charter-r4-verb-needs-adjectives.md`](0078-charter-r4-verb-needs-adjectives.md) | Charter R4 | Proposed |
| [`0079-charter-r5-noun-fields-private.md`](0079-charter-r5-noun-fields-private.md) | Charter R5 | Proposed |
| [`0080-charter-r6-mutation-via-public-verb.md`](0080-charter-r6-mutation-via-public-verb.md) | Charter R6 | Proposed |
| [`0081-charter-r7-nouns-never-call-goals.md`](0081-charter-r7-nouns-never-call-goals.md) | Charter R7 | Proposed |
| [`0082-charter-r8-goals-read-snapshots.md`](0082-charter-r8-goals-read-snapshots.md) | Charter R8 | Proposed |
| [`0083-charter-r10-noun-verb-contracts.md`](0083-charter-r10-noun-verb-contracts.md) | Charter R10 | Proposed |
| [`0084-charter-r11-one-definition-per-meaning.md`](0084-charter-r11-one-definition-per-meaning.md) | Charter R11 | Proposed |
| [`0085-charter-r12-contracts-versioned.md`](0085-charter-r12-contracts-versioned.md) | Charter R12 | Proposed |
| [`0086-charter-r14-goal-calls-via-public-contract.md`](0086-charter-r14-goal-calls-via-public-contract.md) | Charter R14 | Proposed |
| [`0087-charter-r15-shared-logic-on-noun.md`](0087-charter-r15-shared-logic-on-noun.md) | Charter R15 | Proposed |
| [`0088-charter-r16-goal-is-use-case.md`](0088-charter-r16-goal-is-use-case.md) | Charter R16 | Proposed |
| [`0089-charter-r17-no-workflow-citizen.md`](0089-charter-r17-no-workflow-citizen.md) | Charter R17 | Proposed |
| [`0090-charter-r18-compensation-in-calling-goal.md`](0090-charter-r18-compensation-in-calling-goal.md) | Charter R18 | Proposed |
| [`0091-charter-r19-no-hand-authored-exec-graph.md`](0091-charter-r19-no-hand-authored-exec-graph.md) | Charter R19 | Proposed |
| [`0092-charter-r21-generated-impact.md`](0092-charter-r21-generated-impact.md) | Charter R21 | Proposed |
| [`0093-charter-r22-superseded-adrs-marked.md`](0093-charter-r22-superseded-adrs-marked.md) | Charter R22 | Proposed |
| [`0094-charter-r23-gate-noun-field-writes.md`](0094-charter-r23-gate-noun-field-writes.md) | Charter R23 | Proposed |
| [`0095-charter-r24-gate-copied-adjectives.md`](0095-charter-r24-gate-copied-adjectives.md) | Charter R24 | Proposed |
| [`0096-charter-r25-noun-adjective-tests.md`](0096-charter-r25-noun-adjective-tests.md) | Charter R25 | Proposed |
| [`0097-charter-r32-taint-one-boundary.md`](0097-charter-r32-taint-one-boundary.md) | Charter R32 | Proposed |
| [`0098-charter-r33-no-escape-hatch-mutation.md`](0098-charter-r33-no-escape-hatch-mutation.md) | Charter R33 | Proposed |
| [`0099-agent-noun-package-structure.md`](0099-agent-noun-package-structure.md) | Agent noun package structure | Proposed |
| [`0100-produce-not-audit.md`](0100-produce-not-audit.md) | Produce is not audit | Proposed |
| [`0101-audit-roles-no-shipping.md`](0101-audit-roles-no-shipping.md) | Audit roles have no shipping authority | Proposed |
| [`0102-charter-systems-section.md`](0102-charter-systems-section.md) | Charter systems section | Proposed |
| [`0103-mandate-inheritance.md`](0103-mandate-inheritance.md) | Mandate inheritance | Proposed |
| [`0104-no-required-model.md`](0104-no-required-model.md) | No required model or agent provider | Proposed |
| [`0105-two-rule-corpora.md`](0105-two-rule-corpora.md) | Two rule corpora | Proposed |
| [`0106-bind-or-remove-published-rule.md`](0106-bind-or-remove-published-rule.md) | Bind or remove | Proposed |
| [`0107-check-tests-exactly-its-claim.md`](0107-check-tests-exactly-its-claim.md) | Check tests exactly its claim (R36) | Proposed |
| [`0108-interview-working-set-gcarr-goals.md`](0108-interview-working-set-gcarr-goals.md) | Interview working set, GCARR, Goal MD, D-list, upgrade refuse | Accepted |
| [`0109-field-common-vernacular.md`](0109-field-common-vernacular.md) | Use the common word of the field | Accepted |
| [`0110-occupancy-stable-tree-identity.md`](0110-occupancy-stable-tree-identity.md) | Occupancy-stable tree identity; second file-walk hash is refuse | Accepted |
| [`0111-identity-locked-skill-bytes.md`](0111-identity-locked-skill-bytes.md) | Lazy-load must not change identity-locked skill bytes | Accepted |

