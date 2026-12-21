# ACTIVE ADRs

This is the **only** file the binding process reads.

Rule: if an ADR is not listed here, it does not apply. No superseded-check logic in the binder. Lineage resolution happens at retirement time, not at bind time.

A plan snapshots this set at bind time. A freshness check fails the plan if ACTIVE changes between bind and emit.

See [ADR 0029](0029-adr-lineage-active-set-and-bind-snapshot.md).

---

| ADR | Lineage | Origin | Effective |
|-----|---------|--------|----------|
| 0001 | L-0001 | charter | 2026-01-01 |
| 0002 | L-0002 | charter | 2026-01-01 |
| 0003 | L-0003 | charter | 2026-01-01 |
| 0004 | L-0004 | charter | 2026-01-01 |
| 0005 | L-0005 | charter | 2026-01-01 |
| 0006 | L-0006 | charter | 2026-01-01 |
| 0007 | L-0007 | charter | 2026-01-01 |
| 0008 | L-0008 | charter | 2026-01-01 |
| 0009 | L-0009 | charter | 2026-01-01 |
| 0010 | L-0010 | charter | 2026-01-01 |
| 0011 | L-0011 | charter | 2026-01-01 |
| 0012 | L-0012 | charter | 2026-01-01 |
| 0013 | L-0013 | charter | 2026-01-01 |
| 0014 | L-0014 | charter | 2026-01-01 |
| 0015 | L-0015 | charter | 2026-01-01 |
| 0016 | L-0016 | charter | 2026-01-01 |
| 0017 | L-0017 | charter | 2026-01-01 |
| 0018 | L-0018 | charter | 2026-01-01 |
| 0019 | L-0019 | charter | 2026-01-01 |
| 0020 | L-0020 | charter | 2026-01-01 |
| 0021 | L-0021 | charter | 2026-01-01 |
| 0023 | L-0023 | charter | 2026-01-01 |
| 0024 | L-0024 | session | 2026-09-22 |
| 0025 | L-0025 | session | 2026-09-22 |
| 0026 | L-0026 | session | 2026-09-22 |
| 0027 | L-0027 | session | 2026-09-22 |
| 0028 | L-0028 | session | 2026-09-22 |
| 0029 | L-0029 | session | 2026-09-22 |
| 0030 | L-0030 | session | 2026-09-22 |
| 0031 | L-0031 | session | 2026-09-23 |
| 0032 | L-0032 | session | 2026-09-23 |
| 0033 | L-0033 | session | 2026-09-23 |
| 0034 | L-0034 | session | 2026-09-23 |
| 0035 | L-0035 | session | 2026-09-23 |
| 0036 | L-0036 | session | 2026-09-23 |
| 0037 | L-0037 | session | 2026-09-23 |
| 0038 | L-0038 | session | 2026-09-23 |
| 0039 | L-0039 | session | 2026-09-23 |
| 0040 | L-0040 | session | 2026-09-23 |
| 0041 | L-0041 | session | 2026-09-23 |
| 0042 | L-0042 | session | 2026-09-23 |
| 0043 | L-0043 | session | 2026-09-23 |
| 0044 | L-0044 | session | 2026-09-25 |
| 0048 | L-0048 | session | 2026-11-07 |
| 0050 | L-0050 | RCA 2026-10-10 SHA-pinned evidence / content identity | 2026-10-10 |
| 0051 | L-0051 | hub-own produce principles | 2026-10-11 |
| 0052 | L-0052 | owner OpenPGP ratification amends 0051 | 2026-10-11 |
| 0054 | L-0054 | RCA 2026-10-20 published-skill author contract | 2026-10-24 |
| 0055 | L-0055 | RCA 2026-10-25 staged activation of gate machinery | 2026-10-25 |
| 0057 | L-0057 | session | 2026-11-07 |
| 0058 | L-0058 | session | 2026-11-07 |
| 0059 | L-0059 | session | 2026-11-07 |
| 0060 | L-0060 | session | 2026-11-10 |
| 0061 | L-0061 | issue #126 release readiness checklist | 2026-11-21 |
| 0062 | L-0062 | constraint stack | 2026-11-27 |
| 0063 | L-0063 | ADR decision-point register | 2026-11-27 |
| 0064 | L-0064 | lifecycle state in document header | 2026-11-27 |
| 0065 | L-0065 | type-dependency and upward walk | 2026-11-27 |
| 0066 | L-0066 | last-release comparison base | 2026-11-28 |
| 0067 | L-0067 | zero variance (R35) | 2026-11-28 |
| 0068 | L-0068 | hard gates (R30) | 2026-11-28 |
| 0069 | L-0069 | hard boundary I/O (R31) | 2026-11-28 |
| 0070 | L-0070 | binary requirement audits (R27) | 2026-11-28 |
| 0071 | L-0071 | binding matrix unbound fails (R28) | 2026-11-28 |
| 0072 | L-0072 | promote only when bindable (R29) | 2026-11-28 |
| 0073 | L-0073 | RCA names a process not a person | 2026-11-28 |
| 0074 | L-0074 | RCA fix at the failed level | 2026-11-28 |
| 0075 | L-0075 | patching emit without process change is a defect | 2026-11-28 |
| 0076 | L-0076 | charter R2 | 2026-11-28 |
| 0077 | L-0077 | charter R3 | 2026-11-28 |
| 0078 | L-0078 | charter R4 | 2026-11-28 |
| 0079 | L-0079 | charter R5 | 2026-11-28 |
| 0080 | L-0080 | charter R6 | 2026-11-28 |
| 0081 | L-0081 | charter R7 | 2026-11-28 |
| 0082 | L-0082 | charter R8 | 2026-11-28 |
| 0083 | L-0083 | charter R10 | 2026-11-28 |
| 0084 | L-0084 | charter R11 | 2026-11-28 |
| 0085 | L-0085 | charter R12 | 2026-11-28 |
| 0086 | L-0086 | charter R14 | 2026-11-28 |
| 0087 | L-0087 | charter R15 | 2026-11-28 |
| 0088 | L-0088 | charter R16 | 2026-11-28 |
| 0089 | L-0089 | charter R17 | 2026-11-28 |
| 0090 | L-0090 | charter R18 | 2026-11-28 |
| 0091 | L-0091 | charter R19 | 2026-11-28 |
| 0092 | L-0092 | charter R21 | 2026-11-28 |
| 0093 | L-0093 | charter R22 | 2026-11-28 |
| 0094 | L-0094 | charter R23 | 2026-11-28 |
| 0095 | L-0095 | charter R24 | 2026-11-28 |
| 0096 | L-0096 | charter R25 | 2026-11-28 |
| 0097 | L-0097 | charter R32 | 2026-11-28 |
| 0098 | L-0098 | charter R33 | 2026-11-28 |
| 0099 | L-0099 | agent noun package structure | 2026-11-28 |
| 0100 | L-0100 | produce is not audit | 2026-11-28 |
| 0101 | L-0101 | audit roles have no shipping authority | 2026-11-28 |
| 0102 | L-0102 | charter systems section | 2026-11-28 |
| 0103 | L-0103 | mandate inheritance | 2026-11-28 |
| 0104 | L-0104 | no required model | 2026-11-28 |
| 0105 | L-0105 | two rule corpora | 2026-11-28 |
| 0106 | L-0106 | bind or remove published rule | 2026-11-28 |
| 0107 | L-0107 | check tests exactly its claim | 2026-11-29 |
| 0108 | L-0108 | interview working set GCARR Goal MD D-list | 2026-12-19 |
| 0109 | L-0109 | field common vernacular | 2026-12-20 |
| 0110 | L-0110 | occupancy-stable tree identity | 2026-12-20 |
| 0111 | L-0111 | identity-locked skill bytes | 2026-12-12 |

When an ADR is superseded, remove it from this table and add its successor. Update INDEX status in the same change.
