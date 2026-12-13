# Getting started (about five minutes)

**Product = Natural Language Compiler** ([Natural Language Compiler (NLC)](../../TERMS.md#nlc) practice). This page is the NLC compiler docs home (`docs/nlc/compiler/`); it is not a second public roof.

1. **Install**

   Linux:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Zygotic-AI/Natural-Language-Compiler/main/scripts/install.sh | bash
   ```

   macOS:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Zygotic-AI/Natural-Language-Compiler/main/scripts/install.sh | /bin/bash
   ```

   Windows (PowerShell):

   ```powershell
   Set-ExecutionPolicy -Scope Process Bypass -Force
   irm https://raw.githubusercontent.com/Zygotic-AI/Natural-Language-Compiler/main/scripts/install.ps1 | iex
   ```

   From a keyboard, the documented `curl | bash` asks **global** (this user) or **local** (this git repo), then `Lazy-load skills (disable-model-invocation)? Y/n`. Answers come from the keyboard (`/dev/tty`), not from the curl pipe. Enter defaults are local and **Y**. `CI` set, or no `/dev/tty`, takes those defaults without asking and prints them. Local needs a git repo; outside one, type **global** or pass `--global`. Flags: `--global` / `--local`, or `NLC_INSTALL_SCOPE=global|local`. After a local pin, PATH `nlc` in that repo execs the repo copy and passes every argument through. Default **Y** writes `disable-model-invocation: true` on the skills this install copies, except Planit (`planit/SKILL.md`), which is copied unchanged so identity can pass. `n` writes `false` on those other copied skills. Skills already present that this install did not copy are left alone. Install runs `./nlc planit-identity --loaded` on the destination Planit copies; a mismatch is `INSTALL:NOT_MET`.

2. **Open your [app repo](../../TERMS.md#adopter)** in Cursor (or work in this hub for charter/tool changes).

   From the repo root run **`./nlc`** (dashboard). See [`docs/nlc/MENU.md`](../MENU.md).

3. **`/interview`** — state the outcome; bind goals, requirements, and [knowledge domains](../../TERMS.md#knowledge-domain). Use [INTERVIEW-PATTERNS.md](INTERVIEW-PATTERNS.md) when stuck. Stop when gaps are closed or explicitly [waived](../../TERMS.md#waived). Do not emit product code in this pass.

4. **`/planit`** — load → plan → bind → generate (one artifact) → [gate](../../TERMS.md#gate) → [verify](../../TERMS.md#verify) (`./nlc verify-deep`). See [PROCESS.md](PROCESS.md).

5. **Red vs green** — in your [app repo](../../TERMS.md#adopter): `./nlc verify` (CI) and `./nlc ship-check`. Use `/verify` in the agent when [verify](../../TERMS.md#verify) fails. [Ship](../../TERMS.md#ship) needs human `Released-by:` on `CONFIRM.md`.

Adopt a new repo: [BOOTSTRAP.md](../../adoption/BOOTSTRAP.md). Words: [GLOSSARY.md](GLOSSARY.md).
