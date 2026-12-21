# ADR 0060 — Install scope (global or local) and PATH dispatch

- Status: Accepted
- Decision-point: install-scope-path-dispatch
- Date: 2026-11-10
- Revision: 4
- Deciders: Human manager
- Ratified-by: Human manager (install into the current repo; PATH commands exec the repo copy, 2026-11-10; keyboard is `/dev/tty` not stdin, 2026-12-12; Enter defaults are local + lazy-on, 2026-12-13; doctor and preflight follow lock `store`, 2026-12-19)
- Class: E (boundary meaning of where the hub copy lives) + C (install use-case)
- Corpus: nlc
- Amends: [ADR 0015](0015-distribution-lock-and-version-store.md) (`store: project` layout and operator contract)
- Related: [ADR 0018](0018-human-cli-interview-on-gap.md) (gap copy), [ADR 0054](0054-published-skill-author-contract.md) (author check on the hub copied tree), [ADR 0111](0111-identity-locked-skill-bytes.md) (identity-locked Planit bytes)
- Product story and reasons: [`docs/nlc/FEATURES.md`](../docs/nlc/FEATURES.md) item 2
- Version class of this change: **patch** (keyboard, Enter defaults, and doctor/preflight follow lock `store`; same two install questions)

## Context

[ADR 0015](0015-distribution-lock-and-version-store.md) named `store: project` on the lock file. Install still always wrote the user store (`~/.local/share/nlc`) and PATH `nlc` always ran that hub. A repo could not pin its own copy. Upgrading the machine-wide install dragged every repo along.

The operator contract for the pin is: the installer prompts **global** or **local**; any PATH shell command that **is** the global version, when a version exists in the current repo, calls that version and passes all the args.

Revision 1 gated that prompt on stdin being a terminal (`-t 0` / `IsInputRedirected`). The only advertised install is `curl | bash` (and `irm | iex`). That command always has piped stdin, so the advertised install never prompted. Answers already go to `/dev/tty`. The gate must be the same device.

Revision 2 kept Enter defaults as global and lazy-off. [Issue 185](https://github.com/Zygotic-AI/Natural-Language-Compiler/issues/185) (install: prompt every option at a keyboard; otherwise take local + lazy-load without asking) is the product choice for those defaults. Keyboard detection stays `/dev/tty`.

Revision 3 on `release/v0.10.0` left `./nlc doctor` and `./nlc` preflight checking `~/.agents/skills` even after a local pin. Revision 4 binds those checks (and `doctor fix`) to `.nlc/lock.json` `store` and requires `assert-install-local-doctor-passes.py`, and keeps the keyboard and Enter-default decisions from v0.9.1 / v0.9.2.

## Decision

1. **Two install scopes.** `global` — user store, `~/.local/bin` shim, overlay hub skills into `~/.agents/skills`. `local` — hub bytes under `<repo>/.nlc` (`store: project`, `store_path: .nlc`), `./nlc` in that repo if missing, overlay hub skills into `<repo>/.agents/skills`. Local does not write the user-store hub or `~/.agents/skills`. Both scopes still install or refresh the PATH shim so dispatch works.

2. **How scope and lazy-load are chosen.** `--global` / `--local` or `NLC_INSTALL_SCOPE=global|local` win for scope. **Keyboard** is: `CI` unset **and** `/dev/tty` is a usable character device (Windows: `CI` unset and `UserInteractive`). Stdin being a pipe is not “no keyboard.” If scope flags are empty and there is a keyboard, prompt on `/dev/tty` (Windows: `Read-Host` / console), not on stdin: global or local. Enter or empty is **local**. The lazy-load question uses the same keyboard test; Enter, `y`, `yes`, or any other answer except `n` / `no` is **true**. If there is no keyboard (`CI` set, or no usable `/dev/tty` / non-interactive host), take those Enter defaults without a prompt, and print the resolved `scope` and `lazy-load` as taken.

3. **Local needs a current repo.** Git worktree root walking from cwd. If none: refuse with problem + fix (cd into a repo, `git init`, or `--global`). Do not write a hub into an unrooted directory. No-keyboard default local therefore fails outside a git repo unless `--global` / `NLC_INSTALL_SCOPE=global` is set.

4. **PATH dispatch.** Identity of “the global version” is the installed path (`~/.local/bin/nlc` or `nlc.cmd`), not the script text. If this process is that shim, walk up from cwd. If `nlc` / `nlc.cmd` exists and is not this shim, `exec` it with unmodified argv. Else if `.nlc/lock.json` has `store: project` and that store’s `hub/tools/nlc.py` exists, exec that Python with `--project` the lock’s repo and the same argv. Failed exec is `NOT_MET`, not silent fall-back. The repo copy must not apply the PATH-shim check (no recursion). `NLC_HUB` does not skip this dispatch on the global shim.

5. **Skills.** Local overlay uses the same hub-only staging author check as global ([ADR 0054](0054-published-skill-author-contract.md)), then copies into the repo skills tree, not mixed home skills. Doctor and `./nlc` preflight resolve that tree from the lock (`store: project` → `<repo>/.agents/skills`; otherwise `~/.agents/skills`) through one reader (`lock_store_for_project`). They must not hard-code the home folder. An existing lock that is unreadable is a refuse (interview problem + fix), not a fall-through to the home folder and not `doctor fix --global`. `doctor fix` re-runs install with `--local` or `--global` from the same `store`, cwd the app root.

6. **Git.** The lock is the pin (committed). `.nlc/hub`, `.nlc/versions/`, and `.nlc/current` default gitignored. Vendoring those bytes is out of this record.

7. **Windows PATH command.** The file in `~/.local/bin/nlc.cmd` is the dispatching launcher (`scripts/nlc-launcher.cmd`), not the adopter `templates/adopter/nlc.cmd` (that file treats its own directory as `--project`).

## Consequences

- `python3 tools/nlc-init.py --store project` may write a project lock and copy the hub into the new app’s `.nlc`.
- `lock_validate` accepts `user` | `workspace` | `project` (schema already did). `workspace` remains unimplemented as an install prompt.
- Hub clone `./nlc` already is a repo version; PATH `nlc` inside that clone execs it.
- Documented `curl | bash` from a keyboard asks. CI and cron set `CI` (or have no `/dev/tty`) and take defaults.
- Tests that must not prompt set `CI=1`. Capture of stdout is not “no keyboard.”
- First-run `curl | bash` outside a git repo: type **global**, or pass `--global`. Enter (local) refuses without a worktree.

## Rejected

- Hub as a git submodule inside the app repo (ADR 0015).
- Prompting on piped stdin (`read` would eat the script).
- Treating stdin TTY (`-t 0`) or `IsInputRedirected` as the keyboard (that makes the documented one-liner never prompt).
- Grading mixed destination skills after install.
- Letting `NLC_HUB` skip PATH dispatch when the binary is the global shim.
- Identity = “this file contains dispatch code” (a copied launcher in `./nlc` would loop).

## Proposal (G-PROPOSE)

- **Change class:** E + C
- **Nouns / verbs / goals touched:** distribution lock (`store`), `goals/hub_install`, PATH launchers, adopter `./nlc`
- **Adjectives that must hold:** documented `curl | bash` from a keyboard prompts; `CI` or no `/dev/tty` takes Enter defaults (local, lazy-on) without hanging and prints them; local pin survives a later global upgrade; author check still runs on the hub copy; doctor PASSes after local install when skills exist only under the repo and `~/.agents/skills` is empty
- **Non-goals:** workspace-root shared store; committing hub bytes; changing global overlay when the operator picked global
- **Tests:** `fitness-install-scope.py`; `assert-install-curl-pipe-prompts-passes.py`; `assert-install-noninteractive-defaults-passes.py`; `assert-install-local-dispatch-passes.py`; `assert-install-local-outside-repo-fails.py`; `assert-install-foreign-skills-passes.py`; `assert-install-local-doctor-passes.py`
- **Impact:** PATH `nlc` in a locally pinned repo runs that hub; the documented one-liner asks when a person is at the keyboard; no-keyboard install pins the current repo and lazy-loads copied skills; doctor and preflight follow lock `store`
