---
name: interview
description: NLC guided conversation — extract the human's **goals**, **requirements**, and **knowledge domains** in plain language; map to patterns internally; hand off to build when ready. Use /interview anytime, not only before first compile. ADR 0036: those three writings only; everything else is inference.
disable-model-invocation: true
---

# Interview (UC1)

**Human promise (ADR 0017 + ADR 0036):** the adopter writes **goals**, **requirements**, and **knowledge domains**; **you** extract those three, derive everything else, and ask simple questions. Do **not** ask them to name ADRs, rule ids, thought anchors, manifests, or tags. Do **not** send them to read `INTERVIEW-PATTERNS.md` or other long docs—load that catalog yourself from `INTERVIEW-PATTERNS.md` and match their goal (greenfield vs brownfield, PCI/compliance packs, stuck on next step, etc.).

Outcome-only intake when the work is bind-before-build. This can be **PLANIT step 1** / AWL Phase 0–1 compressed. Do not generate noun or goal code in this skill.

SSOT: `docs/nlc/compiler/PROCESS.md` § Interview; `INTENT-SURFACE.md`.

## Gate (default-closed)

| Criterion | Blocking? | Pass when |
| --------- | --------- | --------- |
| Outcome one-line | yes | Problem, user, success shape stated |
| Goal named | yes | At least one goal in the human's words or explicit “no new goals” with reason |
| Requirements stated | yes | Constraints / standards / “must / must not” stated or `Waived:` with reason |
| Knowledge domains | yes | Facts the compile must not invent, stated or `Assumption:` / `Waived:` with reason |
| Emit forbidden | yes | No PLANIT generate, no durable code writes |
| No derived authorship | yes | Human was not asked to author plans, ADR ids, rule ids, anchors, manifests, or tags |
| Working folder | yes | `.nlc/interview/<id>/` has keep-list files (not a raw transcript) | path |
| Numbered review accepted | yes | Human accepted the numbered list | chat |
| GCARR closed | yes | No identified GCARR item is `open` | `gcarr-board.json` |
| Integrate from ids | yes | Packet strings come from accepted Goal/Const/DK ids | `python3 tools/nlc-interview-integrate.py` |

## When you block (ADR 0018)

When you must stop before bind-ready, speak to the human in **plain language**—not `MET` / `NOT_MET` tokens as the only explanation. Use this order:

1. **Problem** — one sentence: what blocked progress.
2. **What's wrong** — concrete gaps (files, facts, decisions), all known blockers in one pass.
3. **Ask** — direct questions only they can answer.
4. **Choices** — valid remediation paths when more than one exists (default suggestion OK).
5. **Example** — copy-paste `./nlc …` or agent prompts (`/planit`, `/verify`) that shorten the loop.

## Procedure

0. If `./nlc` shows **YOUR QUEUE** items, ask: continue that work or start something new? Do not make them re-read the menu.
1. State **outcome** — this is the **goal**, not a feature list.
2. Elicit **requirements** — standards, constraints, “must / must not.” Propose ADRs and rules yourself from those requirements; do not ask the human to name them.
3. Elicit **knowledge domains** — facts the compile must not invent. Call **knowledge-steward** `load-knowledge-domain`; `flag-gap`; new facts via `propose-fact` (human accepts).
4. Record open gaps; loop until bind-ready or stop with numbered blockers. If you cannot infer a binding, **refuse and report the gap** — never ask the human to supply derived artifacts.
4a. Write keep-list files under `.nlc/interview/<id>/` (one NLC object per file: Goal, Fact, knowledge domain, or Const). Dialectic in chat; update the board file in the background. Numbered repeat-back; the human accepts the list (drop “not relevant”); then GCARR; then integrate. Do not copy from chat as SSOT.
4b. GCARR board: prefixes `G` `C` `A` `R` `Rec`; states `open` | `resolved` | `withdrawn`. Interview is not finished while any identified item is `open`. When they ask for a list, show **open only**.
5. Hand off to **build & compile** (**`/planit`**) with a short resolution table when they are ready to generate; or route to another menu step (e.g. `nlc new`, pack install) without codegen. When bind-ready, run `python3 tools/nlc-interview-integrate.py --interview <id> --outcome "…"` so `.nlc/interview-packet.json` is filled from accepted Goal/Const/DK ids (merge, fail closed on conflict) and conforms to `integrity/schemas/interview-packet.schema.json` (`required` array including `knowledge_domains`; `schema` set to `1`). Optional packet field: `recorded_at`. Run `python3 tools/validate-interview-packet.py` on the packet path before handoff (UC1; `./nlc verify` refuses without a valid packet). `/planit` always starts this extract cycle.
6. **Queue (CLI, not hand-edited JSON):** Proposed ADRs land in **Requirements** automatically. While requirements are unfinished, do not advance to build. When ratified and bind-ready: `./nlc maintainer guide handoff-build`. After policy edits: `./nlc maintainer guide policy-change --change kind:id` or `./nlc maintainer guide requirements-dirty`.
7. **Shell (you run this, not the human):** `./nlc maintainer requirements` after ratification; `./nlc` to refresh queue; `./nlc verify` (packet). Do not run `./nlc verify-deep` until compile has produced `goals/` or `domain/**/*.py`. On verify fail the human uses **`/verify`** (ADR 0020–0021). Judgment gates: `docs/nlc/HUMAN-JUDGMENT-GATES.md`.
8. **Version class:** before ratifying material policy or scope changes, confirm patch / minor / major with the human when unclear — `.agents/instructions/change-version-class.md`.

## Done signals

- Gate table all blocking rows true when bind-before-build was in scope
- Handoff block lists goal ids / requirement refs / knowledge-domain facts in scope when applicable
- Human knows the next step in plain language (often “build the next piece” → `/planit`), not “read a doc”
