# ADR 0109 — Use the common word of the field

- Status: Accepted
- Date: 2026-12-20
- Revision: 1
- Deciders: Human manager
- Class: C (process)
- Corpus: nlc
- Decision-point: field-common-vernacular
- Version class of this change: **minor** (new writing rule; not a published-contract break)

## Context

Agents and docs used made-up names for things that already have a common word in their field. Example: git already says **branch**, **commit**, **push**, **merge**, **tag**. Calling `release/v0.10.0` a "release line" hid whether commits were **merged** into that **branch** or only **pushed** on a different **branch**.

The product owner (2026-12-20): use the common, decades-old words of the field. Do not invent new names for those things.

## Decision

1. **Field word wins.** If a field already has a common word for a thing, that word is required. Any other name for that same thing is forbidden in this repo (docs, ADRs, skills, tools, issues, chat from agents in this repo).
2. **Git.** Required words include **branch**, **commit**, **push**, **merge**, **tag**, **checkout**, **pull request**. Forbidden: calling a git **branch** a "line", "release line", or any other made-up name.
3. **Product names stay.** Names for NLC things that have no prior field word (Planit, Goal MD, GCARR) stay. They must not be used as synonyms for git, GitHub, HTTP, or other field words.
4. **Known-bad.** A git **branch** is called a "line" (or "release line") and the text is accepted.

Repo-wide replace of existing invented names is GitHub issue [#193](https://github.com/Zygotic-AI/Natural-Language-Compiler/issues/193). This ADR is the rule. The issue is the sweep.

## Consequences

- Chat and docs say **merged into `release/v0.10.0`**, not "on the release line".
- `git push` of a feature **branch** is not a **merge** into `release/v*`.
- New invented synonyms fail the known-bad landmine. Growing the denylist is part of #193.

## Rejected

- Keeping hub nicknames ("line") next to git words.
- Waiting for a glossary before forbidding the nicknames.
- Scanning the whole hub in this change (that is #193).

## Proposal (G-PROPOSE)

- **Change class:** C
- **Nouns / verbs / goals touched:** none in `domain/`. Writing rule + landmine.
- **Adjectives that must hold:** specimen that calls a git branch a "line" is NOT_MET; a specimen that says **branch** is MET.
- **Non-goals:** finishing the repo-wide sweep (#193); tagging `v0.10.0`.
- **Tests:** `tools/fitness-field-common-vernacular.py`; `tools/assert-field-common-vernacular-fails.py`.
- **Impact:** agents and docs must use field-common words from this ADR forward.
