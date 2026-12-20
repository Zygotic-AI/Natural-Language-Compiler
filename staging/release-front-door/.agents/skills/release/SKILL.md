---
name: release
description: Hub release. Use when the user wants to release, ship, tag, or run ./release.
disable-model-invocation: true
---

# Release (`/release`)

Full steps live in this skill so they are not standing agent context (`AGENTS.md` only points here).

## Gate (default-closed)

| Criterion | Blocking? | Pass when (true if…) | Evidence |
| --------- | --------- | -------------------- | -------- |
| Version confirmed | yes | Human confirmed the version (the in-flight `release/v*` line, or a new one to create) | this chat |
| Line exists | yes | `release/vX.Y.Z` exists, or was created after that confirm | git |
| Path chosen | yes | more work on this line, **or** merge to `main` and tag that same version | this chat |
| Tag commands blocked | yes | `./release validate`, `sign`, `main`, and `tag` are not started unless merge-and-tag was chosen after confirm | no those commands yet |

Until this gate **PASS**es, do not run `./release validate`, `./release sign`, `./release main`, or `./release tag`.

## Procedure

1. Detect an in-flight `release/v*` (local or origin).
2. Confirm that version with the human. If none exists, confirm the version to create.
3. Create `release/vX.Y.Z` if needed. Pause after create is allowed.
4. Ask: more work on this line, or merge to `main` and tag that same version.
5. **More work:** stop. Do not run validate, sign, main, or tag.
6. **Merge-and-tag:** run the release goal. The goal checks the existing checklist (version from the branch name; first item names each open milestone issue). If that first item fails, that is more work, not a tag.

The goal imports the derived mandated-path list (`integrity/mandated-paths.json` from `python3 tools/derive-mandated-paths.py`).

```bash
./goals/hub_release/execute.sh
```

Or the thin entrypoint, which calls the same goal:

```bash
./release validate
./release sign --armor <file>
./release main
./release tag
```

Give the owner only the text between the `RELEASE_SIGN_BLOCK` markers, never commands. Never create armor. Do not move an existing tag, reset `main`, or force-push. Do not write `Released-by:` (adopter ship).

If a command's output contradicts the docs, fix the tool or the docs; never tell the owner to ignore or reinterpret it (`jidoka-ssot-output.md`).

## Done signals

- Gate blocking rows true
- More work: stopped without validate/sign/main/tag
- Merge-and-tag: release goal result reported; tag name matches the confirmed version
