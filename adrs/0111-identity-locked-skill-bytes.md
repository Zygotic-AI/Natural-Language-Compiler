# ADR 0111 — Lazy-load must not change identity-locked skill bytes

- Status: Accepted
- Decision-point: identity-locked-skill-bytes
- Date: 2026-12-12
- Revision: 1
- Deciders: Human manager
- Ratified-by: Human manager (lazy-load must not change a skill whose bytes are identity-locked, 2026-12-12)
- Class: F (install integrity)
- Corpus: nlc
- Amends: [ADR 0060](0060-install-scope-and-path-dispatch.md) (skills overlay after hub copy)
- Related: [ADR 0054](0054-published-skill-author-contract.md) (post-install check is not optional)
- Product story and reasons: [`docs/nlc/FEATURES.md`](../docs/nlc/FEATURES.md)
- Version class of this change: **patch** (restores “the skill install tells you to run must pass the identity check”; no new install mode)

## Context

Lazy-load rewrites `disable-model-invocation` on every staged `SKILL.md`. A piped or CI install never sees a terminal, so that flag becomes `false`. Planit identity hashes the whole installed file against `integrity/planit-skill-registry.json`, which was taken from the unrewritten hub file. Hub-tree fingerprint verify does not see the destination copy. Install could print `INSTALL:MET` while the copy the session loads could not pass identity.

One ignored frontmatter line is enough to load a different skill and still pass. Identity must keep hashing the whole file.

## Decision

1. **Identity-locked skills are copied, not rewritten.** `apply_skill_invocation_flag` skips any `SKILL.md` whose path ends in `planit/SKILL.md` (`.agents` or `.cursor`). Those files are copied with rsync or cp and are not opened for a frontmatter edit. Other hub skills still get `disable-model-invocation: true` when lazy-load is on and `false` when it is off. Skills already in the destination that did not come from this hub stay untouched. Lazy-load is not written back into `.nlc/hub`.

2. **Install runs the identity command on the destination file.** After the copy, install runs `./nlc planit-identity --loaded <agents-skills>/planit/SKILL.md`. Non-zero is `INSTALL:NOT_MET`. The failure text says the installed Planit bytes do not match `integrity/planit-skill-registry.json`. It does not suggest skipping verify or loading a different path. The same check runs on `.cursor/skills/planit/SKILL.md` when that copy was written. This check is not behind `NLC_SKIP_VERIFY`.

3. **Enforcement is the skip plus that command**, not this decision text. Do not teach the identity check to ignore the frontmatter line.

## Consequences

- Piped local install leaves both Planit copies at the registry hash for the version being installed.
- Other installed hub skills still follow the lazy-load flag.
- Hub source Planit and the registry stay the published bytes.

## Rejected

- Ignoring the `disable-model-invocation` line in the identity hash.
- Hand-editing an already-installed Planit copy and leaving the installer as it is.
- Writing lazy-load back into the hub tree.
- A new install mode.

## Proposal (G-PROPOSE)

- **Change class:** F
- **Nouns / verbs / goals touched:** `goals/hub_install`
- **Adjectives that must hold:** installed Planit bytes match the hub registry; other copied hub skills still follow lazy-load; hub tree Planit stays unrewritten
- **Non-goals:** changing Planit identity hashing; changing the registry; a new install scope
- **Tests:** `assert-install-foreign-skills-passes.py` (Planit stays `true` and matches the registry); `assert-install-planit-identity-passes.py`
- **Impact:** piped install no longer rewrites Planit; install fails closed if the destination Planit would fail identity
