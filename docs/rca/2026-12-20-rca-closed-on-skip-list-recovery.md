# RCA: RCA stop test did not fail local recovery of a remaining global loop

**Date:** 2026-12-20
**Queue id:** RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY
**Status:** closed (preventive implemented on rca-stop-test-loop-v010: RCA stop test §2.2 fails local recovery of a remaining global loop; packet refuses skip-list growth)
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** the rca failure to recognize it hadn't gone deep enough in the process loop. This was a failure of several principles: (1) don't leave a known problem to be fixed again later — in this case it wasn't just leaving it to be fixed again, it's actual plan was to constantly let the failure happen and then reactively resolve it. (2) optimize global before optimizing local. The local optimization is writing a recovery for the failure, which is a good practice, but it ignored that the process flow was left unoptimized by that decision.

---

## 1. Error condition

**Observed.** Commit `8a9d59e` recorded RCA-PLANIT-HASH-OCCUPANCY-AFTER-SIGN with **Status: closed (record + packet; preventive already on `4b73059`)**. The one thing was: occupancy landmine completeness must also require Planit `source_tree_hash` unchanged. That is adding a name to the occupancy skip list.

**Observed.** The same record §8 stated the next occupancy path could still stale Planit identity. The closed RCA’s operating plan for the class was: let the next fingerprint fail, then add that name to the list.

**Observed.** Packet at `8a9d59e`: `failed_level` **Codified constraint**; `domain_definition` the landmine `.py`; `fix.adds` one landmine row. RCA stop test §2.2 (stop when the candidate is not itself an output of another process we control) accepted that landmine-row add as terminal. The named-list completeness law remained the process.

**Observed.** Operator recut of the occupancy instance (`3b46f73`) retired **occupancy completeness as a named fingerprint list**. That recut is the occupancy one thing (ADR 0110). This RCA is the stop-test hole that let the shallow close stand.

**Not inferred.** `4b73059` did skip occupancy in `source_tree_hash` and add that name to the landmine. That bandage is not this RCA’s one thing.

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| First RCA closed: add Planit `source_tree_hash` to the occupancy landmine named list | RCA stop test §2.2 accepted a landmine-row add as terminal |
| RCA stop test §2.2 accepted a landmine-row add as terminal | RCA stop test §2.2 does not fail a candidate whose mechanism is local recovery of a remaining global process loop |

**Stop test.** The one thing changes **RCA stop test §2.2 does not fail a candidate whose mechanism is local recovery of a remaining global process loop**. That process is not an output of another process we control, because it is the written rule for when RCA may stop. One more climb is “who wrote `8a9d59e`,” which names an agent (ADR 0025 forbids). Changing only the packet validator, without amending §2.2, fails this test: that refuse row is local recovery of the same unoptimized stop-test flow.

---

## 3. Impact / scope

Hub `/rca`. A packet can MET and a record can close while the one-thing’s operating mechanism is still (a) calculate skip (b) catch the miss (c) add that instance to the list (d) calculate again. Occupancy identity (ADR 0110) is the recut of the occupancy instance, not this preventive.

---

## 4. Timeline

- 2026-10-25 RCA named Planit `source_tree_hash` as a second whole-tree digest; occupancy bound hub digest.
- `3317e6e` then `4b73059`: occupancy skip copied onto the next fingerprint that failed `0061.6` / `0061.7`.
- `8a9d59e` first occupancy RCA: landmine must include Planit; Status closed; §2.2 treated the landmine-row add as terminal.
- Operator: that is the (a)(b)(c)(d) loop; climb higher.
- `3b46f73` recut: named-list completeness is the loop.
- 2026-12-20 operator: the shallow RCA failed to recognize it had not gone deep enough; principles: do not leave a known problem to be fixed again later (here: the plan was to let it fail and recover); optimize global before local.
- First write of this record named a slogan (“RCA may not close on a local recovery…”) and keyed prevention off the record admitting recurrence. Operator: that is not the quality bar. Recut: the hole is §2.2; the mechanism is skip-list growth as the one-thing, whether or not the prose admits the next instance.

---

## 5. Mechanism on reproduction

**Confirmed.** First record (`git show 8a9d59e:docs/rca/2026-12-20-planit-hash-occupancy-after-sign.md`):

- One thing = add `source_tree_hash` to the landmine’s named completeness set.
- Status closed on the instance bandage `4b73059`.
- Operating plan for the class: the next occupancy path can still stale Planit identity.

**Confirmed.** Existing §2.2 fails generated code, plans, and candidates that have a named producer. It does **not** fail a candidate that names a real process (the occupancy landmine) whose mechanism is still local recovery of a remaining global loop (the named completeness list). That is how the first RCA “passed” the stop test while staying inside (a)(b)(c)(d).

**Confirmed (principles).** Jidoka: do not leave the problem for the next session; fix at source. The first RCA’s plan was to leave the class in place and recover each miss. Optimize global before local: a landmine row is a good recovery; using it as the one-thing left the named-list flow unoptimized. The defective first write of *this* record made the same error: a close-refuse slogan keyed off honest prose, instead of a stop-test clause on the recovery mechanism.

---

## 6. The one thing

**Amend RCA stop test §2.2:** a candidate fails the stop test when its operating mechanism is local recovery of a remaining global process loop. That mechanism includes:

- (a) calculate skip (b) catch the miss (c) add that instance to a skip / completeness / landmine list (d) calculate again
- any planned operating model that is: let the class fail, then reactively resolve it

Climb until the one thing retires that loop. A landmine row may remain as detection. It cannot be the one thing.

That binds jidoka (do not leave a known problem; do not plan to let it fail and recover) and global-before-local (do not take the local recovery as the one thing while the process flow stays unoptimized). It does not depend on the record admitting the next instance.

---

## 7. Prevention test

If **RCA stop test §2.2 had failed candidates whose mechanism is local recovery of a remaining global process loop** had been in place **before** `8a9d59e`, **the first occupancy RCA could not have closed on “occupancy landmine completeness must also require Planit `source_tree_hash`”** because that candidate’s mechanism is (b) catch the Planit miss (c) add Planit to the named completeness list (d) hash again — the named-list flow is still the process. The packet would print `RCA_PACKET:NOT_MET`. Status could not be closed. The session would have been forced to climb to retiring named-list completeness (the recut that became occupancy-stable tree identity). A silent record with the same `fix.adds` would still fail; honesty in §8 is not the gate.

---

## 8. Contributing factors

- ADR 0025 net-retire is counted (`len(adds)` vs `len(retires)`), so “list of 2 names” → “list of 3 names” looks like a retire. That is why the packet MET. It is not the one thing: fixing array-length without amending §2.2 is another local recovery.
- Recurring-defect trigger (RCA standard §1) was already in the timeline (`3317e6e` then this fail) and did not force climb to the class law.
- Occupancy recut (ADR 0110) fixes that instance class; it does not bind RCA close.
- First write of this record: slogan close-refuse + prevention keyed off admitting recurrence. Same class: local wording, unoptimized stop test.

---

## 9. Preventive action

Implemented: RCA stop test §2.2 loop-fail clause; NLC-0025-04; `validate-rca-packet` skip-list-growth refuse; landmine `assert-rca-packet-skip-list-growth-fails`. Tracked: `TODO` row RCA-RCA-CLOSED-ON-SKIP-LIST-RECOVERY preventive ✔.

**Verification:** `python3 tools/validate-rca-packet.py examples/rca-packet-skip-list-growth/kb-skip-list-growth.json` → `RCA_PACKET:NOT_MET`. Silent twin → `NOT_MET`. Occupancy recut packet → `MET`. This RCA packet → `MET`. `python3 tools/assert-rca-packet-skip-list-growth-fails.py` → `ASSERT:PASS`.

---

## 10. Follow-up

None for prevention. Occupancy-stable tree identity stays the occupancy recut, not this gate. Packet enforcement without the §2.2 amendment is follow-up only if the stop-test change is insufficient — do not ship the packet row first.
