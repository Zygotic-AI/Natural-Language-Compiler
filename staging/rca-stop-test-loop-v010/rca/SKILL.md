---
name: rca
description: Root cause analysis — one preventive change at the terminal producer. Use when the user types /rca, a gate fails twice, or Planit failure routing says RCA.
disable-model-invocation: true
---

# RCA (`/rca`)

Read **[`references/root-cause-analysis-standard.md`](references/root-cause-analysis-standard.md)** before any RCA answer. That file is the SSOT. This skill is the invocation.

Do not improvise from chat memory. Do not stop at "fix the code" or "fix the plan" when those are outputs of a process we control.

## Gate (default-closed)

| Criterion | Blocking? | Pass when |
| --------- | --------- | --------- |
| Standard loaded | yes | This turn read `references/root-cause-analysis-standard.md` |
| Error condition | yes | Bounded, reproducible evidence (command, exit, log, path) |
| Producer chain | yes | `{output, producer}` rows constructed from **this** failure; not a stored rung list |
| Stop test | yes | One thing names the terminal producer; that producer is not a chain `output`; the candidate's mechanism is not local recovery of a remaining global process loop (skip-list growth) |
| Prevention test | yes | "If {change} had been in place before the failure, {condition} could not have occurred because {mechanism}." |
| One thing | yes | Exactly one change; §3 bar; not a list |
| Packet (hub file) | yes when writing `docs/rca/*.packet.json` with `recorded_at` on or after 2026-12-19 | `python3 tools/validate-rca-packet.py <packet>` prints `RCA_PACKET:MET` |

Until this gate **PASS**es, do not claim the one thing and do not write an RCA record as done.

## Procedure

1. Read the standard (blocking).
2. Run standard §4 in order. Construct the producer chain from evidence. Apply the stop test. Complete the prevention test.
3. Put **producer chain**, **stop test**, **one thing**, and **prevention test** in chat.
4. When the instance is hub-scoped and non-trivial, write `docs/rca/YYYY-MM-DD-<slug>.md` from [`references/rca-record-TEMPLATE.md`](references/rca-record-TEMPLATE.md) and a `.packet.json`. Run `python3 tools/validate-rca-packet.py` on that packet.
5. Track **one** preventive action. Re-run the original failing command after the change.

## Done signals

- Gate blocking rows true
- Chat contains the four required sentences/tables (chain, stop test, one thing, prevention test)
- Hub packet MET when a packet was written
