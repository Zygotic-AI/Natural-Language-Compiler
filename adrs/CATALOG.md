# ADR Catalog

One-line summaries of every ADR — active or not. Human navigation and search only. **Never used for binding.** The binder reads only [ACTIVE.md](ACTIVE.md).

See [ADR 0029](0029-adr-lineage-active-set-and-bind-snapshot.md).

| ADR | One-line | Status | Lineage |
|-----|----------|--------|--------|
| 0001 | Zero-variance integrity, binding matrix, binary audits | active | L-0001 |
| 0002 | Scope of P2 | active | L-0002 |
| 0003 | Systems extension: agent nouns | active | L-0003 |
| 0004 | Produce→fitness handoff, default-closed | active | L-0004 |
| 0005 | SSOT exit evidence in produce packages | active | L-0005 |
| 0006 | How loud a published-contract change is | active | L-0006 |
| 0007 | Tags, primitives, reduced ADRs | active | L-0007 |
| 0008 | Nouns do not inherit nouns | active | L-0008 |
| 0009 | Primitives are interior functions | active | L-0009 |
| 0010 | Gate immediately after every generate | active | L-0010 |
| 0011 | NLC product naming (compiler vs compiled system) | active | L-0011 |
| 0012 | Halt when a binding constraint is not uniquely resolved | active | L-0012 |
| 0013 | Requirements checked at entry; list all missing | active | L-0013 |
| 0014 | Semver upgrade chain; explicit noop migrations | active | L-0014 |
| 0015 | Version store, lock file, tarball install | active | L-0015 |
| 0016 | Hub has no built-in compliance; packs v0.2 | active | L-0016 |
| 0017 | Human surface: jargon-free UX, menu/order | active | L-0017 |
| 0018 | Interview on gap/failure for all human surfaces | active | L-0018 |
| 0019 | Guided flow: queue is a scan of document headers | active | L-0019 |
| 0020 | Human shell vs agent-invoked tools | active | L-0020 |
| 0021 | verify fingerprints; verify-deep; /verify skill | active | L-0021 |
| 0022 | release preflight, notes gate before verify | superseded by 0061 | L-0022 |
| 0023 | Compiler rule receipts, instant audit scope | active | L-0023 |
| 0024 | NLC factory spine: bind-or-remove, two corpora, fractal emit | active | L-0024 |
| 0025 | Belief layer: perfect code via process, no blame, factory | active | L-0025 |
| 0026 | X1–X3 real runners: action-plan, reverse-audit, manifest enforce | active | L-0026 |
| 0027 | Emit-from-prose compiler: constrained Step/Action/Emit → pipeline JSON | active | L-0027 |
| 0028 | Closed atomic verb set (hub baseline, adopter extends) | active | L-0028 |
| 0029 | INDEX, CATALOG, ACTIVE; bind reads only ACTIVE | active | L-0029 |
| 0030 | Pipeline wire: sequence X1/X2/X3/X5/X6 around every emit | active | L-0030 |
| 0031 | Charter ratification program + backlog SSOT | active | L-0031 |
| 0032 | Charter ownership and mutation (R1–R8) | active | L-0032 |
| 0033 | Charter contracts (R9–R12) | active | L-0033 |
| 0034 | Charter goal shape and composition (R13–R19) | active | L-0034 |
| 0035 | Charter knowledge and enforcement (R20–R25, R32–R33) | active | L-0035 |
| 0036 | Humans write goals, requirements, and knowledge domains | active | L-0036 |
| 0037 | Charter non-R surfaces §6 / §16 ratification pointers | active | L-0037 |
| 0038 | No memory in process — gates or TODO, never “remember” | active | L-0038 |
| 0039 | Single-command human surfaces (one command per step, e.g. `./release validate`) | active | L-0039 |
| 0040 | Process preflight + remediation on NOT_MET | active | L-0040 |
| 0041 | Product completion scope SSOT + hub pack registry v1 | active | L-0041 |
| 0042 | Rule IR hub product boundary (ADR 0007 v1 vs semantic expansion) | active | L-0042 |
| 0043 | UC14 adopt-time composable v1 vs cross-primitive IR expansion | active | L-0043 |
| 0046 | This repository's Planit skill is the one that plans | rejected | L-0046 |
| 0047 | Active ADR approval is a hash receipt | superseded | L-0047 |
| 0048 | Every executable file has one Boundary-Based shape | active | L-0048 |
| 0049 | Release planner owns every intentional stop | superseded by 0061 | L-0049 |
| 0050 | Evidence binds to content fingerprints, not git commit ids | active | L-0050 |
| 0051 | Hub-own produce principles SG1–SG3 | active | L-0051 |
| 0052 | Owner OpenPGP sidecar format; one signature per ADR | active | L-0052 |
| 0053 | Text retrofit for stale 0051/0052 sentences | rejected | L-0053 |
| 0054 | Published-skill author contract (one checklist, pre-release and post-install) | accepted | L-0054 |
| 0055 | Staged activation of gate machinery | accepted | L-0055 |
| 0056 | Per-file detached owner signatures for ADRs; manifest stays single-signed | superseded by 0061 | L-0056 |
| 0057 | One tag-time signature over the checker digest | active | L-0057 |
| 0058 | Harness- and model-agnostic | active | L-0058 |
| 0059 | ADR revision and history | active | L-0059 |
| 0060 | Install scope (global or local) and PATH dispatch | active | L-0060 |
| 0061 | Release readiness checklist | active | L-0061 |
| 0062 | Constraint stack: intake → extract → codified if/then | active | L-0062 |
| 0063 | One named decision point per ADR; overlap fails | active | L-0063 |
| 0064 | Lifecycle state lives in the document header | active | L-0064 |
| 0065 | Type-dependency file and upward fingerprint walk | active | L-0065 |
| 0066 | Last-release comparison base is newest v*.*.* tag on main | active | L-0066 |
| 0067 | Zero variance (R35) | active | L-0067 |
| 0068 | Hard gates complete/incomplete (R30) | active | L-0068 |
| 0069 | Hard boundary I/O (R31) | active | L-0069 |
| 0070 | Binary requirement audits (R27) | active | L-0070 |
| 0071 | Binding matrix unbound fails (R28) | active | L-0071 |
| 0072 | Promote only when bindable (R29) | active | L-0072 |
| 0073 | RCA names a process, not a person | active | L-0073 |
| 0074 | RCA fix at the failed level | active | L-0074 |
| 0075 | Patching emit without process change is a defect | active | L-0075 |
| 0076 | Charter R2 | active | L-0076 |
| 0077 | Charter R3 | active | L-0077 |
| 0078 | Charter R4 | active | L-0078 |
| 0079 | Charter R5 | active | L-0079 |
| 0080 | Charter R6 | active | L-0080 |
| 0081 | Charter R7 | active | L-0081 |
| 0082 | Charter R8 | active | L-0082 |
| 0083 | Charter R10 | active | L-0083 |
| 0084 | Charter R11 | active | L-0084 |
| 0085 | Charter R12 | active | L-0085 |
| 0086 | Charter R14 | active | L-0086 |
| 0087 | Charter R15 | active | L-0087 |
| 0088 | Charter R16 | active | L-0088 |
| 0089 | Charter R17 | active | L-0089 |
| 0090 | Charter R18 | active | L-0090 |
| 0091 | Charter R19 | active | L-0091 |
| 0092 | Charter R21 | active | L-0092 |
| 0093 | Charter R22 | active | L-0093 |
| 0094 | Charter R23 | active | L-0094 |
| 0095 | Charter R24 | active | L-0095 |
| 0096 | Charter R25 | active | L-0096 |
| 0097 | Charter R32 | active | L-0097 |
| 0098 | Charter R33 | active | L-0098 |
| 0099 | Agent noun package structure | active | L-0099 |
| 0100 | Produce is not audit | active | L-0100 |
| 0101 | Audit roles have no shipping authority | active | L-0101 |
| 0102 | Charter systems section | active | L-0102 |
| 0103 | Mandate inheritance | active | L-0103 |
| 0104 | No required model or agent provider | active | L-0104 |
| 0105 | Two rule corpora | active | L-0105 |
| 0106 | Bind or remove published rule | active | L-0106 |
| 0107 | Check tests exactly its claim (R36) | active | L-0107 |
| 0108 | Interview working set, GCARR, Goal MD, D-list, upgrade refuse | active | L-0108 |
| 0109 | Use the common word of the field | active | L-0109 |
| 0110 | Occupancy-stable tree identity | active | L-0110 |
| 0111 | Lazy-load must not change identity-locked skill bytes | active | L-0111 |
