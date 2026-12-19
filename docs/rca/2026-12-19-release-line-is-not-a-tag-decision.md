# RCA: open `release/v*` line treated as the version to tag

**Date:** 2026-12-19
**Queue id:** RCA-V010-TAG-FROM-LINE
**Status:** open (RCA only; implement the preventive action only if the operator asks)
**Skill:** [`/rca`](../../.agents/skills/rca/SKILL.md)

**Scope (user words):** why the session thought we should be releasing v0.10.0, in light of the version-class review, the release document, and the process used to arrive at v0.10.0.

---

## 1. Error condition

**Observed.** After the operator asked for the steps to bring the `/rca` quality work to full release, the session named **hub release of `v0.10.0`**: recut onto `origin/release/v0.10.0`, then `/release` steps 3–7 (`./release validate`, sign, `main`, `tag`). It said start-release for 0.10.0 was already done because that branch exists.

**Observed.** Version class for this change had already been recorded as **patch** (gate-tooling; no new requirement pack). Asked whether this merited a minor, the session said no, then still pointed ship at `release/v0.10.0`.

**Observed.** GitHub milestone [Planit Sharpening - v0.10.0](https://github.com/Zygotic-AI/Natural-Language-Compiler/milestone/1) is **7 open, 0 closed**. Master [#142](https://github.com/Zygotic-AI/Natural-Language-Compiler/issues/142) done-when is every sub-issue closed. That check was not run until the operator asked to review the issues.

**Observed.** [`docs/adoption/RELEASE.md`](../adoption/RELEASE.md) / ADR 0061: step 1 cuts `release/vX.Y.Z` from `main`; step 2 **lands** change PRs on that line; steps 3–7 **tag**. Cloud agent SOP names `preferred base_branch` `release/v0.10.0` for **PRs**, not for the tag.

**Not inferred.** The operator did not type `/release` or name `v0.10.0` as the tag in that ask.

---

## 2. Producer chain

| Output | Producer |
| ------ | -------- |
| Chat: perform hub release of `v0.10.0` (steps 3–7) | The “steps to full release” answer |
| The “steps to full release” answer | Infer the tag version from Cloud `preferred base_branch` and/or an existing `release/v*` ref |
| Infer the tag version from Cloud `preferred base_branch` and/or an existing `release/v*` ref | ADR 0061 `/release` intake |

**Stop test.** The one thing changes **ADR 0061 `/release` intake**. That process is not an output of another process we control, because it is the hub release law that should have forced land-vs-tag and scheduled done-when before a version to tag was named. One more climb is “who writes ADRs,” which is not the unbound-input gate.

---

## 3. Impact / scope

Hub only. Would have pointed `/release validate|sign|main|tag` at a minor line whose scheduled Planit Sharpening work is not done. Does not change adopter `Released-by:`.

---

## 4. Timeline

- Plan for `/rca` quality upgrade recorded version class **patch** and landing on `release/v0.10.0`.
- Operator: steps to bring this to full release.
- Session: remaining seven-step release of **v0.10.0**.
- Operator: does this merit a minor? Session: no; still land on 0.10.0.
- Operator: review scheduled issues for v0.10.0. Session: milestone 7 open, 0 closed; do not tag on those merits.
- Operator: `/rca` why we thought we should release v0.10.0.

---

## 5. Mechanism on reproduction

**Confirmed.** Same inputs reproduce the answer: (1) Cloud preferred base `release/v0.10.0`, (2) `origin/release/v0.10.0` exists, (3) ADR 0061 / `RELEASE.md` seven commands with no land-vs-tag intake, (4) “full release” without `/release` and without naming a version. The session maps (1)+(2) onto (3) steps 3–7. Version-class **patch** and the GitHub milestone done-when are not blocking rows in `/release` or `RELEASE.md`.

---

## 6. The one thing

**Put a refuse at the start of the seven-step hub release procedure** (the `/release` skill; its written law is ADR 0061).

Until the human **names the version to tag**, or a listed done-when for that version is actually complete, that procedure must not treat any version as the one we are tagging. An existing `release/v0.10.0` branch, and Cloud’s preferred PR base pointing at that branch, do not count as naming the version.

That is one change: a front door on `/release`. It is not a list of extra rules. Land-vs-tag and “don’t infer from the branch name” are what that refuse asks.

---

## 7. Prevention test

If **`/release` had refused to name a tag version until the human named it or that version’s listed done-when was complete**, the “full release” answer **could not** have been “hub release of v0.10.0,” because you had not named 0.10.0 as the tag and Planit Sharpening (the GitHub milestone for that number) is 7 open / 0 closed.

---

## 8. Contributing factors

- Cloud SOP sets PR base to `release/v0.10.0`; that is a landing instruction.
- `take-me-literally` already requires one question on ambiguous “full release” (land vs tag); it is not a machine gate on `/release`.
- `docs/nlc/FEATURES.md` next milestone is full requirement import, not Planit Sharpening.

---

## 9. Preventive action

One item: add that front-door refuse to ADR 0061 and `.agents/skills/release/SKILL.md`. Do not implement until the operator asks. Tracked: `TODO` row RCA-V010-TAG-FROM-LINE.

**Verification after implement:** a “full release” ask with only an existing `release/v0.10.0` ref and an incomplete milestone must **stop** with one question (land vs tag / which version) and must not name `./release validate|tag` for that version.

---

## 10. Follow-up

None required for prevention. Optional: FEATURES vs GitHub milestone numbering (v0.10.0 vs Upcoming 1 import) is a separate story-SSOT defect.
