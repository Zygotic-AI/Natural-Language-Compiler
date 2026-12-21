# ADR Index

Full history of every ADR. Nothing is ever deleted. This is the audit trail.

Each entry: number, created date, origin (source, page, line), status, successor, lineage id.

The binder does **not** read this file. It reads [ACTIVE.md](ACTIVE.md). This file exists for audit, traceability, and human investigation.

Rejected, superseded, revoked, and removed files live under [history/](history/). Current files stay in this directory.

See [ADR 0029](0029-adr-lineage-active-set-and-bind-snapshot.md) and [ADR 0059](0059-adr-revision-and-history.md).

| ADR | Created | Origin | Status | Successor | Lineage |
|-----|---------|--------|--------|-----------|--------|
| 0001 | 2026-01-01 | charter | active | — | L-0001 |
| 0002 | 2026-01-01 | charter | active | — | L-0002 |
| 0003 | 2026-01-01 | charter | active | — | L-0003 |
| 0004 | 2026-01-01 | charter | active | — | L-0004 |
| 0005 | 2026-01-01 | charter | active | — | L-0005 |
| 0006 | 2026-01-01 | charter | active | — | L-0006 |
| 0007 | 2026-01-01 | charter | active | — | L-0007 |
| 0008 | 2026-01-01 | charter | active | — | L-0008 |
| 0009 | 2026-01-01 | charter | active | — | L-0009 |
| 0010 | 2026-01-01 | charter | active | — | L-0010 |
| 0011 | 2026-01-01 | charter | active | — | L-0011 |
| 0012 | 2026-01-01 | charter | active | — | L-0012 |
| 0013 | 2026-01-01 | charter | active | — | L-0013 |
| 0014 | 2026-01-01 | charter | active | — | L-0014 |
| 0015 | 2026-01-01 | charter | active | — | L-0015 |
| 0016 | 2026-01-01 | charter | active | — | L-0016 |
| 0017 | 2026-01-01 | charter | active | — | L-0017 |
| 0018 | 2026-01-01 | charter | active | — | L-0018 |
| 0019 | 2026-01-01 | charter | active | — | L-0019 |
| 0020 | 2026-01-01 | charter | active | — | L-0020 |
| 0021 | 2026-01-01 | charter | active | — | L-0021 |
| 0022 | 2026-01-01 | charter | superseded | 0061 | L-0022 |
| 0023 | 2026-01-01 | charter | active | — | L-0023 |
| 0024 | 2026-09-22 | session | active | — | L-0024 |
| 0025 | 2026-09-22 | session | active | — | L-0025 |
| 0026 | 2026-09-22 | session | active | — | L-0026 |
| 0027 | 2026-09-22 | session | active | — | L-0027 |
| 0028 | 2026-09-22 | session | active | — | L-0028 |
| 0029 | 2026-09-22 | session | active | — | L-0029 |
| 0030 | 2026-09-22 | session | active | — | L-0030 |
| 0031 | 2026-09-23 | session | active | — | L-0031 |
| 0032 | 2026-09-23 | session | active | — | L-0032 |
| 0033 | 2026-09-23 | session | active | — | L-0033 |
| 0034 | 2026-09-23 | session | active | — | L-0034 |
| 0035 | 2026-09-23 | session | active | — | L-0035 |
| 0036 | 2026-09-23 | session | active | — | L-0036 |
| 0037 | 2026-09-23 | session | active | — | L-0037 |
| 0038 | 2026-09-23 | session | active | — | L-0038 |
| 0039 | 2026-09-23 | session | active | — | L-0039 |
| 0040 | 2026-09-23 | session | active | — | L-0040 |
| 0041 | 2026-09-23 | session | active | — | L-0041 |
| 0042 | 2026-09-23 | session | active | — | L-0042 |
| 0043 | 2026-09-23 | session | active | — | L-0043 |
| 0044 | 2026-09-25 | session | active | — | L-0044 |
| 0045 | 2026-09-26 | session | superseded | 0061 | L-0045 |
| 0046 | 2026-10-08 | session | rejected | — | L-0046 |
| 0047 | 2026-10-08 | session | superseded | 0052 | L-0047 |
| 0048 | 2026-10-08 | session | active | — | L-0048 |
| 0049 | 2026-10-09 | RCA 2026-10-09 release stops outside planner | superseded | 0061 | L-0049 |
| 0050 | 2026-10-10 | RCA 2026-10-10 SHA-pinned evidence / content identity | active | — | L-0050 |
| 0051 | 2026-10-11 | hub-own produce principles | active | — | L-0051 |
| 0052 | 2026-10-11 | owner OpenPGP ratification amends 0051 | active | — | L-0052 |
| 0053 | 2026-10-13 | text retrofit for stale 0051/0052 sentences | rejected | — | L-0053 |
| 0054 | 2026-10-24 | RCA 2026-10-20 published-skill author contract | active | — | L-0054 |
| 0055 | 2026-10-25 | staged activation of gate machinery | active | — | L-0055 |
| 0056 | 2026-10-25 | per-file detached owner signatures for ADRs | superseded | 0061 | L-0056 |
| 0057 | 2026-10-31 | one tag-time signature over the checker digest | active | — | L-0057 |
| 0058 | 2026-11-07 | harness- and model-agnostic | active | — | L-0058 |
| 0059 | 2026-11-07 | ADR revision and history | active | — | L-0059 |
| 0060 | 2026-11-10 | install scope global or local; PATH nlc execs the repo copy | active | — | L-0060 |
| 0061 | 2026-11-21 | issue #126 release readiness checklist | active | — | L-0061 |
| 0062 | 2026-11-27 | constraint stack (intake → extract → codified) | active | — | L-0062 |
| 0063 | 2026-11-27 | one named decision point per ADR | active | — | L-0063 |
| 0064 | 2026-11-27 | lifecycle state lives in the document header | active | — | L-0064 |
| 0065 | 2026-11-27 | type-dependency file and upward state walk | active | — | L-0065 |
| 0066 | 2026-11-28 | last-release comparison base | active | — | L-0066 |
| 0067 | 2026-11-28 | zero variance (R35) | active | — | L-0067 |
| 0068 | 2026-11-28 | hard gates (R30) | active | — | L-0068 |
| 0069 | 2026-11-28 | hard boundary I/O (R31) | active | — | L-0069 |
| 0070 | 2026-11-28 | binary requirement audits (R27) | active | — | L-0070 |
| 0071 | 2026-11-28 | binding matrix unbound fails (R28) | active | — | L-0071 |
| 0072 | 2026-11-28 | promote only when bindable (R29) | active | — | L-0072 |
| 0073 | 2026-11-28 | RCA names a process not a person | active | — | L-0073 |
| 0074 | 2026-11-28 | RCA fix at the failed level | active | — | L-0074 |
| 0075 | 2026-11-28 | patching emit without process change is a defect | active | — | L-0075 |
| 0076 | 2026-11-28 | charter R2 | active | — | L-0076 |
| 0077 | 2026-11-28 | charter R3 | active | — | L-0077 |
| 0078 | 2026-11-28 | charter R4 | active | — | L-0078 |
| 0079 | 2026-11-28 | charter R5 | active | — | L-0079 |
| 0080 | 2026-11-28 | charter R6 | active | — | L-0080 |
| 0081 | 2026-11-28 | charter R7 | active | — | L-0081 |
| 0082 | 2026-11-28 | charter R8 | active | — | L-0082 |
| 0083 | 2026-11-28 | charter R10 | active | — | L-0083 |
| 0084 | 2026-11-28 | charter R11 | active | — | L-0084 |
| 0085 | 2026-11-28 | charter R12 | active | — | L-0085 |
| 0086 | 2026-11-28 | charter R14 | active | — | L-0086 |
| 0087 | 2026-11-28 | charter R15 | active | — | L-0087 |
| 0088 | 2026-11-28 | charter R16 | active | — | L-0088 |
| 0089 | 2026-11-28 | charter R17 | active | — | L-0089 |
| 0090 | 2026-11-28 | charter R18 | active | — | L-0090 |
| 0091 | 2026-11-28 | charter R19 | active | — | L-0091 |
| 0092 | 2026-11-28 | charter R21 | active | — | L-0092 |
| 0093 | 2026-11-28 | charter R22 | active | — | L-0093 |
| 0094 | 2026-11-28 | charter R23 | active | — | L-0094 |
| 0095 | 2026-11-28 | charter R24 | active | — | L-0095 |
| 0096 | 2026-11-28 | charter R25 | active | — | L-0096 |
| 0097 | 2026-11-28 | charter R32 | active | — | L-0097 |
| 0098 | 2026-11-28 | charter R33 | active | — | L-0098 |
| 0099 | 2026-11-28 | agent noun package structure | active | — | L-0099 |
| 0100 | 2026-11-28 | produce is not audit | active | — | L-0100 |
| 0101 | 2026-11-28 | audit roles have no shipping authority | active | — | L-0101 |
| 0102 | 2026-11-28 | charter systems section | active | — | L-0102 |
| 0103 | 2026-11-28 | mandate inheritance | active | — | L-0103 |
| 0104 | 2026-11-28 | no required model or agent provider | active | — | L-0104 |
| 0105 | 2026-11-28 | two rule corpora | active | — | L-0105 |
| 0106 | 2026-11-28 | bind or remove published rule | active | — | L-0106 |
| 0107 | 2026-11-29 | check tests exactly its claim | active | — | L-0107 |
| 0108 | 2026-12-19 | interview working set GCARR Goal MD D-list | active | — | L-0108 |
| 0109 | 2026-12-20 | field common vernacular | active | — | L-0109 |
| 0110 | 2026-12-20 | occupancy-stable tree identity | active | — | L-0110 |
| 0111 | 2026-12-12 | identity-locked skill bytes | active | — | L-0111 |

## Lineage format

When an ADR is rewritten, copy it to [history/](history/) then edit in place (same number). When it is superseded or rejected, move it to history. INDEX keeps the row.

```
| 0142 | 2026-03-01 | policy §4.2 p.12 | superseded | 0198 | L-0142 |
| 0198 | 2026-09-01 | policy §4.2 p.14 | active | — | L-0142 |
```

Same lineage id when a different number replaces a withdrawn decision. ACTIVE reflects only the tip.
