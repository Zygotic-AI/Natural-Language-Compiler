# RCA: RCA closed on a local recovery that left the process loop

**Date:** 2026-12-20
**Queue id:** RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY
**Status:** open (record + packet; do not implement the preventive until asked)
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** the rca failure to recognize it hadn't gone deep enough in the process loop. This was a failure of several principles: (1) don't leave a known problem to be fixed again later — in this case it wasn't just leaving it to be fixed again, it's actual plan was to constantly let the failure happen and then reactively resolve it. (2) optimize global before optimizing local. The local optimization is writing a recovery for the failure, which is a good practice, but it ignored that the process flow was left unoptimized by that decision.

---

## 1. Error condition

**Observed.** Commit `8a9d59e` recorded RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN with **Status: closed (record + packet; preventive already on `4b73059`)**. The one thing was: occupancy landmine completeness must also require Planit `source_tree_hash` unchanged. That is adding a name to the occupancy skip list.

**Observed.** The same record §8 stated: “Re-recording evidence after sign would have papered this instance and still left the next occupancy path able to stale Planit identity.” The closed RCA planned for the class to happen again and to be recovered by growing the list.

**Observed.** Packet at `8a9d59e`: `failed_level` **Codified constraint**; `domain_definition` the landmine `.py`; `fix.adds` one landmine row; `fix.retires` “completeness = hub digest + derive only”; array lengths 1=1. `tools/validate-rca-packet.py` accepts that shape (terminal producer named in `fix.adds`; retire count).

**Observed.** Operator recut: that one thing is (a) calculate skip (b) catch (c) recalc (d) calculate again. Recut record (`3b46f73`) retired **occupancy completeness as a named fingerprint list**.

**Not inferred.** `4b73059` did skip occupancy in `source_tree_hash` and add that name to the landmine. That bandage is not this RCA’s one thing.

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| First RCA closed: add Planit `source_tree_hash` to the occupancy landmine named list | `validate-rca-packet` MET on a skip-list growth (`fix.adds` length = `fix.retires` length) |
| `validate-rca-packet` MET on a skip-list growth | ADR 0025 “retire what it adds” judged by array length |
| ADR 0025 retire judged by array length | RCA may close on a local recovery that leaves the process loop |

**Stop test.** The one thing changes **RCA may close on a local recovery that leaves the process loop**. That process is not an output of another process we control, because it is how a one-thing is allowed to be **closed**. One more climb is “who wrote `8a9d59e`,” which names an agent (ADR 0025 forbids).

---

## 3. Impact / scope

Hub `/rca`. A packet can MET and a record can close while the same error class is still the process (grow the recovery list when the next instance fails). Occupancy identity (ADR 0110) is the recut of the occupancy instance, not this preventive.

---

## 4. Timeline

- 2026-10-25 RCA named Planit `source_tree_hash` as a second whole-tree digest; occupancy bound hub digest.
- `3317e6e` then `4b73059`: occupancy skip copied onto the next fingerprint that failed `0061.6` / `0061.7`.
- `8a9d59e` first occupancy RCA: landmine must include Planit; Status closed; packet MET shape.
- Operator: that is the (a)(b)(c)(d) loop; climb higher.
- `3b46f73` recut: named-list completeness is the loop.
- 2026-12-20 operator: the shallow RCA failed to recognize it had not gone deep enough; principles: do not leave a known problem to be fixed again later (here: plan to let it fail and recover); optimize global before local.

---

## 5. Mechanism on reproduction

**Confirmed.** First record (`git show 8a9d59e:docs/rca/2026-12-20-planit-hash-occupancy-after-sign.md`):

- One thing = add `source_tree_hash` to the landmine’s named completeness set.
- Status closed on the instance bandage `4b73059`.
- Contributing factors keep the next occupancy path able to stale Planit identity.

**Confirmed.** Packet at that commit: `failed_level` is the landmine (Codified constraint), not the occupancy law (Policy). `fix.adds[0]` contains the terminal producer string “occupancy landmine completeness = hub digest + derive_gate_set_paths only…”. Array-length retire PASSes. That is local recovery (another landmine row) with the global flow (named completeness list) left in place.

**Confirmed (principles).** Lean jidoka: “Do not leave the problem for the next person, the next pipeline stage, or the next session”; “Fix at source.” The closed first RCA left the class for the next fingerprint. Operator (2): a landmine row is a good recovery; using it as the one-thing ignored that the process flow stayed unoptimized.

---

## 6. The one thing

**RCA may not close on a local recovery that leaves the process loop.** A one-thing that extends a skip list, named completeness set, or landmine row for a class that can still recur is refuse. The record cannot be closed while it states the next instance of the same class remains. Global process (the loop) before local recovery (the extra row).

That is jidoka (do not leave a known problem) bound on RCA close, not a second occupancy landmine row.

---

## 7. Prevention test

If **RCA may not close on a local recovery that leaves the process loop** had been in place **before** `8a9d59e`, **the first occupancy RCA could not have closed with “add Planit to the landmine named list”** because that record already stated the next occupancy path could still stale Planit identity, which is leaving the problem, and because adding a name to the completeness list is local recovery of a remaining named-list flow.

---

## 8. Contributing factors

- ADR 0025 net-retire is counted (`len(adds)` vs `len(retires)`), so “list of 2 names” → “list of 3 names” looks like a retire.
- Recurring-defect trigger (RCA standard §1) was already in the timeline (`3317e6e` then this fail) and did not force climb to the class law.
- Occupancy recut (ADR 0110) fixes that instance class; it does not bind RCA close.

---

## 9. Preventive action

One item: RCA stop test + packet gate refuse a one-thing that is instance recovery on a remaining process loop (skip-list / named completeness growth; closed record that admits the class can recur). Do not implement until the operator asks. Tracked: `TODO` row RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY preventive.

**Verification after implement:** the `8a9d59e` packet shape is `RCA_PACKET:NOT_MET`. A recut that retires the named-list law remains MET.

---

## 10. Follow-up

None for prevention. Occupancy-stable tree identity stays the occupancy recut, not this gate.
