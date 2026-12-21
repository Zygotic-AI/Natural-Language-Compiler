# Product features

Living SSOT for **what NLC already does**, **what we are thinking about**, **which of those sit on a milestone**, and **why**.

This file is not an architecture decision record. Records that must be enforced as law live under [`adrs/`](../../adrs/). This file keeps the story and the use cases so a teammate can ask an agent “why is this before that?” and get the same reasons we used here, without rehashing them with the original operator first.

**How to read**

| Section | Meaning |
| ------- | ------- |
| [Words](#words) | Operator terms used in this file |
| [Released](#released) | Shipped features, newest first. The shipped version is the newest git tag. |
| [Upcoming](#upcoming) | Features we are thinking about. Longer than what we will put on milestones. Order here is the intended sequence, not a frozen calendar. |
| [Also on the thinking list](#also-on-the-thinking-list-not-sequenced-into-113) | Features we want, not ordered into 1–13 yet |
| [Milestones](#milestones) | Slices we are actually scheduling. High confidence in the next one. Each further slice is more likely to move. We do not invent a long chain of milestones we already know will be wrong by the time we get there. |
| [Outstanding branches](#outstanding-branches) | Branch tips that are not `main` and not a release line. When none remain, the section lists the deleted names and why, and has no open table. Not Upcoming. |

When a reason or use case is spoken in planning, it is written here in the same change.

Companion maps (what the practice *does*, live gaps, task log): [`docs/JOBS-TO-BE-DONE.md`](../JOBS-TO-BE-DONE.md), [`docs/USE-CASES.md`](../USE-CASES.md), [`FINDINGS.md`](../../FINDINGS.md), [`TODO`](../../TODO).

**Dictionary:** [`docs/TERMS.md`](../TERMS.md) is the repo dictionary. Short consumer list: [`GLOSSARY.md`](compiler/GLOSSARY.md). Operator words for this product story also live in [Words](#words) so we do not reuse “runtime” or “decision record” for two different shapes.

---

## Words

| Word | Meaning here |
| ---- | ------------ |
| **Policy / standard / etc** | The source you import constraints from (policy, standard, legal email, coding standard, compliance pack, …). Not every file is this. **Interview** is the path when there is no such source. |
| **Accepted decision** | Human-accepted law. Today written as an ADR. Current file is the law. Previous bytes stay in `adrs/history/` when superseded or rewritten. |
| **Chain choice** | Any pick the AI makes on the compile chain (including which already-accepted constraints bind to this atomic action). Recorded in the binding / execution records. Not its own ADR file. If the pick changes law or resolves a pack conflict, it is **promoted**: the human accepts or edits it as an accepted decision. Silent accept is not the rule. |
| **Running app** | The customer’s compiled application while it is executing. NLC work (interview, import/approve constraints, compile, verify, ship) is **not** called runtime. |
| **Dirty predicate** | A step that can look finished while a required accept, code, or recompile is still undone. `/release` lists these instead of leaving the human to reconstruct the queue. |
| **Call envelope** | Predefined JSON shape for that call type. Every agent/harness call uses one. Nonconforming → abandon that call and stop. File verify still wins if the envelope lies about files. |
| **Call tokens and cost** | Tokens and cost of every agent/model call on the chain, stored on the execution records (tied by ids such as goal id). Not a Cursor hook. Sequenced with Planet produce/audit accounting (Upcoming item 3), after the graph. |
| **Planet** | The NLC execution path that builds artifacts (compile / planit / leaf skills). Product story for how produced work is audited and accounted for — not a second product name for the hub repo. |
| **Artifact manifest** | JSON that accompanies a work product and describes it. Post-production audit consumes the manifest **and** the work product. |
| **Run-level index** | One JSON per Planet run that contains or indexes every artifact manifest from that run. |
| **Lazy-load skills** | The install question `Lazy-load skills (disable-model-invocation)? Y/n`. Enter, `y`, `yes`, or any other answer except `n` / `no` writes `disable-model-invocation: true` on skills that install copies (slash-only). `n` or `no` writes `false` (the model may invoke them). Planit (`planit/SKILL.md`) is identity-locked: install copies it unchanged. |

---

## Released

First public cut was described as v0.1.0 in README history (install, lock, greenfield, interview, compile one step at a time, verify, impact graph, regen of the blast radius). GitHub Releases start at v0.3.0. If a released capability has no tighter version story, it is listed on this line.

The public site (naturallanguagecoding.ai / naturallanguagecompiler.ai) uses the full-job names (trace graph, rewrite MySQL to Oracle, HIPAA as code). Several of those names have a **first slice** in Released and a **full job** in Upcoming. NLC does not ship HIPAA, GDPR, PCI-DSS, or FedRAMP texts. Adopters bring packs.

### v0.1.0 first slice

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| One-line install | curl on Linux/macOS/WSL; PowerShell on Windows | Front door. No product if they cannot install. |
| Checksum-verified install | Tagged tarball into a local version store; bad download refuses | They should not run bytes we did not publish. |
| Compiler lock | App repo pinned to one hub version | Upgrades are a choice, not a surprise. |
| Greenfield app scaffold | `./nlc new` writes `./nlc`, lock, CI verify template | Empty-app path we trust more than existing-code path. |
| Plain-English interview | `/interview` splits what they said into named goals; no emit until goals, requirements, and facts are bound | Site “describe functionality.” Emit from unbound chat is how slop ships. |
| Incremental compile | `/planit` compiles one bound goal; small-context code; stop when a gate fails | Site “compile.” Whole-app dumps hide defects. |
| Tightly scoped emit and refuse | Atomic units; defects at compile time; do not hand-patch generated files | First slice of “no code slop.” Full precise rewrite is still upcoming. |
| Verify path | `./nlc verify` and `./nlc verify-deep`; red uses the five-part ask (problem, what’s wrong, ask, choices, example). Before compile, verify only checks the interview packet. After compile, it checks fingerprints. Hub `release-audit` is `./nlc ship-check`, not prove. | Compile green is not hope. An uncompiled bind-ready app is not a failed compile. |
| Impact graph | Which goals call which noun verbs | Size a change before regenerating. Not yet the three-query trace graph. |
| Delta regeneration | Change one requirement; regen queue for the blast radius | First slice of “update.” Not architecture swap. |
| Human CLI dashboard | `./nlc` shows the queue and a short command map | Humans should not memorize maintainer flags. |

### v0.2.0 compiled-system close and packs

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| Requirement packs | Ingest a policy doc into candidates; human approves; export/install a versioned pack; regen hint after install | Site “add constraints” first slice. Hub still does not ratify policy from chat memory. |
| Hub-local pack list | Curated list when it has entries; empty list means install is not restricted | Honesty: not a public internet registry. |
| Policy to decisions to rules | A standard becomes an accepted decision, then if/then rules the compiler can run | First slice of policy-as-code. Types-and-actions in the app is upcoming. |
| Rule receipts in code | Markers on generated code; ask where a tag is enforced | First slice of auditability. |
| Rules that fight when you accept them | Two accepted rules that are a straight contradiction on the same thing fail before code | Already shipped. Combining rules that are not a fistfight is upcoming. |
| Knowledge facts before generate | Facts bound in interview; stamp before generate; refuse stale stamp | Do not invent requirements at emit. |
| Gate after every generate | Each artifact gated before the next statement; receipt so verify fails if skipped | No batch-generate then pray. |
| Adversarial review | Second role attacks the plan before emit | Writer is not the only eyes. |
| Produce, audit, and ship as separate roles | Human `Released-by:` on `CONFIRM.md` to ship | Compile green is not release. |
| Change class A–F | Ceremony matches risk | Illegal class fails. |
| Breaking-contract acceptance | Break stays red until the requirement is accepted; caller list | Schema diff is not the acceptance. |
| Durable workflows with tagged engines | Durable goals bind to a named engine; bad pairings fail | Engine is a tagged noun, not a fourth citizen. |
| Python call-tree inventory | Verb → interior functions in Python `domain/` | First language only. |
| Language inventory scan | List languages present | Inventory is not parity. |
| Brownfield inventory (beta) | `./nlc adopt-existing`; plan; v1 apply; still add one noun and one goal by hand | Not the full “install into this repo and migrate without starting over.” |
| Closed-set expansion | New primitive or tag is a decision first | Emit does not invent primitive names. |
| Decision log | Accepted decisions recorded; old ones superseded, not deleted | First slice of “all decisions are viewable.” |
| Defects go upstream | Bad emit is an interview/decision/rule miss; hand-patched generated files fail verify | Patching generated code hides the process defect. |
| Emit pipeline gates | No emit if the action is not on the plan or decisions are unbound | Default-closed around emit. |
| Semantic rule apply | Must/forbid on tagged Python goals | First slice. Combining across different actions is upcoming. |
| Human ship check | `./nlc ship-check` | Promotion is human. |
| Compiler upgrade | `./nlc upgrade` walks the version chain | Global upgrade exists. Per-repo install pin is [ADR 0060](../../adrs/0060-install-scope-and-path-dispatch.md). |
| Install doctor | `./nlc doctor` / `doctor fix` check skills in the lock’s install place (the repo after a local pin, the home folder after a global pin) and repair that same scope. An unreadable lock is a refuse, not a home-folder check. | Repair without re-reading the README. A local pin that still greets “skills missing” because doctor looked in `~/.agents/skills` is a false FAIL. |
| Retry idempotency checks | Fail when a retry would double-apply | Fitness, not a dashboard feature. |
| Quality as ops vs defects | Each gate is pass or fail | No partial scores. |
| RCA packet | Record the process miss, not a person | Climb upstream. The packet already ships. Slash `/rca` and a constructed producer-chain stop test are the next tag of this same job (thinking list), not a second feature. |
| TypeScript adapter specimen | Teaching example only | Not “we convert languages.” |
| Adopter CI template | `nlc-init` writes a verify workflow | PRs run `./nlc verify`. |

### v0.3.0–v0.7.0 (already tagged)

| Feature | Version | What the customer gets | Why it is here |
| ------- | ------- | ---------------------- | -------------- |
| Hub release commands with no bump flags | v0.3.0 | Hub maintainers cut a ship with no bump flags | Operator surface, not app compile. |
| No editor hooks | after [ADR 0058](../../adrs/0058-harness-and-model-agnostic.md) | Same compile rules in every harness; `./nlc verify` notices generated files | One rule. Cursor Write/Delete was a v0.3.0 early deny; it did not see shell, other tool connections, or helper agents. Removed. |
| Loadable published skills | v0.4.0 | `/interview`, `/planit`, `/verify` load after install | Skills must parse. |
| Tag-time checker signature | v0.4.1 | Owner signs the checker digest at tag | Thinner than “customer proves the whole release is unedited.” |
| GitHub product name | v0.5.0 | Install from `Zygotic-AI/Natural-Language-Compiler` | Rename. Old name redirects. |
| Python-first compiled systems | v0.5.0 | Python apps compile and gate; other languages are listed, not equal | Honesty until “other languages” upcoming. |
| Install into a specific repo | after [ADR 0060](../../adrs/0060-install-scope-and-path-dispatch.md) | Installer asks global or local. Local pins `.nlc/hub` in that git repo. PATH `nlc` execs the repo copy with the same args. Doctor and preflight follow that pin for skills (`store` on `.nlc/lock.json`). | Greenfield and a bad self-rewrite both need a pin that a later global upgrade does not drag. |

### v0.8.0

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| Lazy-load skills | On a keyboard the installer asks `Lazy-load skills (disable-model-invocation)? y/N`. Enter, `n`, or any other answer writes `disable-model-invocation: false` on the skills this install copies. `y` or `yes` writes `true`. `CI` set, or no `/dev/tty`, does not ask and writes `false`. Skills already in the folder that this install did not copy stay as they are. Hub source skills stay `true`. Planit (`planit/SKILL.md`) is identity-locked and is not rewritten. | Auto-invoke was the install default on this tag. Slash-only lazy load was the opt-in. Enter defaults later became local + lazy-on (issue #185). |
| Product story pack | Feature narratives, operator flows, and the concept graph for what is already tagged and what is still upcoming | One story file, so a later reader does not re-derive the order. Upcoming items stay upcoming. |
| Client verify follows stage | Bind-ready packet is prove before compile. Fingerprints after compile. Hub `release-audit` is ship-check. Fail text is ADR 0018. | v0.8.0 pin on an uncompiled app failed prove for missing `goals/` and fingerprints. That delivered no value. |
| Hub prove is the commit | Hub `./nlc verify` / `ci_fitness.py` is NOT_MET while `git status --porcelain` is non-empty. | Local MET then GitHub red: content-tree stamp hashed `git ls-files` before `git add` (`c321b42`). Docs and regen checklists did not make prove and CI the same object. |

### v0.10.0

This tag took the next unused minor. Work that had been scheduled as Planit Sharpening under v0.10.0 moved to v0.11.0. Later versioned GitHub milestones shifted +1 minor with it.

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| `/release` front door | Detect in-flight `release/v*`, confirm that version, then more work on this branch or merge to `main` and tag that same version | Sitting on `release/v*` is not a tag. |
| Field-common words | If a field already has a common word, that word is required. Git: **branch**, **commit**, **push**, **merge**, **tag**. Law: [ADR 0109](../../adrs/0109-field-common-vernacular.md). Sweep: GitHub #193. | Invented names hid whether commits were merged. |
| Interview working set / GCARR / Goal MD | `/interview` writes one file per NLC object, GCARR, Goal MD identity, D-list, packet receipt, mid-flight upgrade refuse. Law: [ADR 0108](../../adrs/0108-interview-working-set-gcarr-goals.md). | Chat was the board. Goals had no durable identity outside compile emit. |
| Live interview packet schema | The live `/interview` skill matches the packet schema and validator | Skill bytes that do not match the gate ship a lying packet. |
| Doctor follows the lock | Doctor checks skills in the lock’s install place (repo after a local pin, home folder after a global pin) | A local pin that greets “skills missing” because doctor looked in `~/.agents/skills` is a false FAIL. |
| `/rca` constructed chain | Slash `/rca` and a constructed producer-chain stop test; packet gate refuses a non-terminal fix and skip-list growth (add a member to a skip/completeness/landmine set, retire only the previous membership). Stop test fails local recovery of a remaining global loop. | RCA already recorded a process miss; agents still stopped at emit. Stop test still allowed naming a landmine as terminal while the named-list loop remained. |
| ADR 0012 halt | Halt when a binding constraint is not uniquely resolved. Law: [ADR 0012](../../adrs/0012-rule-adoption-conflicts.md) revision 3. | Silent pick among two bindings is not unique resolution. |
| ADR need-signature list | `python3 tools/list-adr-need-signature.py` lists Accepted and Proposed from each ADR file and its sidecar only | Chat and pending-batch files are not SSOT. |
| Sign needed | `python3 tools/sign-needed.py` signs every Accepted ADR, other Accepted document, and the gate-set whose sidecar is missing or does not verify, using the pinned owner key. `--dry-run` lists only. Does not sign Proposed ADRs or the checker-digest. | Listing is not signing. The owner key is not on the agent machine. |
| Numbered ADRs Accepted and signed | Current `adrs/NNNN-*.md` records that were sitting Proposed are Accepted. Each Accepted ADR gets its own OpenPGP sidecar. | We wrote the ADRs to use them. [ADR 0061](../../adrs/0061-release-in-seven-steps.md) item 2 requires every ADR Accepted with its own signature. |
| Occupancy-stable tree identity | One file-walk hash omits occupancy armor. A second independent `rglob`/`ls-files` tree hash is refuse. Law: [ADR 0110](../../adrs/0110-occupancy-stable-tree-identity.md). | `./release sign` then `./release main` must not grow a skip list each time a new fingerprint hashes occupancy. |
| Bind-time content identity on ADR 0050 scan-root produce | A Planit product statement that writes a path in the ADR 0050 evidence scan identifies that artifact by content only (path, packet fields, digest). A resolvable git commit is not a name for it. X2 derives ADR 0050 from the produce path (`should_scan`) and refuses emit while unbound. Law: [ADR 0050](../../adrs/0050-evidence-identity-content-not-history.md). Rule: NLC-0050-01. | Execute-defect preventive on this tag: skip-list execute named a specimen by git commit, remanifested, then failed content-identity at `./release validate`. Grill-me, EGM, and master stay on v0.11.0. Detection at validate (ADR 0050 Decision 5) stays; it is not the coupling. |

### v0.9.2

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| Install Enter defaults | Keyboard Enter, and no-keyboard (`CI` or no `/dev/tty`), take **local** and lazy-load **yes**. No-keyboard prints `no keyboard: not prompting; scope=… lazy-load=…`. Flags still skip the questions. Local still needs a git repo. | Issue #185. Interactive still prompts every option. Detection stays `/dev/tty` so documented `curl \| bash` from a keyboard still asks. Shipped as v0.9.2. |

### v0.9.1

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| Identity-locked Planit at install | Lazy-load does not rewrite `planit/SKILL.md`. After the copy, install runs `./nlc planit-identity --loaded` on the destination Planit copies. Non-zero is `INSTALL:NOT_MET`. Other hub skills still follow the lazy-load flag. Hub source Planit and the registry stay the published bytes. | The skill install tells you to run must pass the identity check. A piped install was rewriting Planit and still printing `INSTALL:MET`. One ignored frontmatter line is enough to load a different skill and still pass. Shipped as v0.9.1, not a new install mode. Law on this tree: [ADR 0111](../../adrs/0111-identity-locked-skill-bytes.md) (renumbered from main’s 0062 so it does not collide with constraint-stack 0062). |
| Keyboard install prompts | The documented `curl \| bash` from a keyboard asks **global** or **local**, then lazy-load. Answers are read from `/dev/tty` (Windows: console `Read-Host`). `CI` set, or no usable `/dev/tty`, takes the Enter defaults and does not hang. Flags skip the questions. | The advertised one-liner always has piped stdin. Gating on stdin TTY made that install never ask. Keyboard is `/dev/tty`, not file descriptor 0. Shipped as v0.9.1. Enter defaults later became local + lazy-on (issue #185). |

### v0.9.0

| Feature | What the customer gets | Why it is here |
| ------- | ---------------------- | -------------- |
| Working from an issue | `AGENTS.md` tells an agent to treat the issue body and the human’s comments as the words, post one result comment, and stop. | Relay bot text was being mixed with the human. |
| Client verify packet | Packet before compile. Fail text is ADR 0018. | A pin on an uncompiled app failed prove and delivered no value. |
| One owned Planit | The hub has one in-repo Planit. | A second copy under zyprompt drifted. |
| Hub release in seven commands | `./release validate`, sign, main, tag. One owner signature after validate. GitHub Release from the tag. | The previous release surface was several overlapping commands. One sequence, nothing else in a release. |

---

## Upcoming

Intended sequence (1–13). More items than we will put on milestones. Convert-language is **not** its own product command; it is explained under Precise rewrite and Brownfield so we do not pretend there is `./nlc convert-language`.

**Already Released (not re-sequenced here).** No editor hooks ([ADR 0058](../../adrs/0058-harness-and-model-agnostic.md)) and install into a specific repo ([ADR 0060](../../adrs/0060-install-scope-and-path-dispatch.md)) — see [Released](#released). They remain prerequisites for self-brownfield.

Order accepted 2026-11-14 in [`FEATURES-AUDIT-REGISTER.md`](FEATURES-AUDIT-REGISTER.md) Stage E: keep the dogfood spine, promote Planet accounting and call envelopes after the trace graph so manifests/ids/envelopes are not bolted onto a finished emit surface.

### 1. Full requirement import

**What.** A **policy / standard / etc** becomes accepted goals and if/then constraints, each citing source, page, and line. The human edits and approves. The agent writes one chunk per pass (a section or a set of goals) and stops. **Interview** stays the path when there is no policy / standard / etc.

**Constraint onboarding (part of this flow).** Each new constraint brings (a) new **adjectives** that need to be applied to data and (b) new **bindings to verbs**. That onboarding will often hit existing adjectives and verbs; those units are rewritten (precise rewrite), not patched by hand.

**Use cases.** Drop a policy PDF/markdown in; do not play twenty questions inside the chunk. Approve or fix the slice. Repeat. The same chain (extract → codified constraint → bind → compile) is generated as part of adapting that policy / standard / etc.

**Why this order.** Dogfood of this repo is “import our own policy / standard / etc.” That import has to exist first. Pack ingest today produces candidates; this is the full job. [ADR 0062](../../adrs/0062-constraint-stack.md) is the stack that import will use (intake → extract → codified if/then). Naming that stack now keeps import from inventing a second shape later.

### 2. Trace graph

**What.** Compile chain for a goal: split into atomic changes/actions → bind to codified constraints → reverse adversarial check that applicable constraints were not left off → execute (emit) each action → adversarial check that the constraints landed in the code. Records are **tied together by ids** (goal id, atomic-action id, constraint id, and so on). Not one mega-file.

**Graph.** All of those records feed **one graph**. You can query any recorded relationship. If the question has to walk several hops, that is normal. Example: “where is policy X implemented in the code?” walks policy → extraction → codified constraint → atomic action → exact code. The graph cannot invent a hop that was never written down.

**First queries we care about** (not a ceiling): from code back to the goal and the accepted decisions / chain choices; from a policy such as PCI to every place it is enforced; find every use of a library, component, or action.

**Use cases.** Site “security / auditability / reproducibility.” Fix a vulnerability in one accepted decision and see every location. Walk a suspicious file back to why it exists. Inspect an entire goal execution by following the ids.

**Why this order.** Precise rewrite, Planet accounting, and “constraints become data types and enforced via code in the running app” need stable ids and blast radius. The v0.1.0 impact graph is goal→verb calls only.

### 3. Planet produce / audit accounting

**What.** The produce → manifest → audit shape for Planet (compile / planit / leaf skills), plus the accounting and run reconstruction that hang on the same ids as the trace graph. Becomes enforceable law (ADR/rules), not FEATURES-only wishes.

**Tenets.**

1. **Everything produced gets an audit.** Any artifact Planet builds is followed by an audit that confirms it was produced correctly.
2. **Every artifact ships with a JSON manifest** (artifact manifest). The manifest accompanies the work product and describes it.
3. **The audit consumes both.** The post-production audit receives the manifest and the work product, and uses both to verify correctness.
4. **One run-level index JSON.** When Planet is executed, it creates a single JSON that either contains or indexes all the manifest JSONs produced during that run.
5. **ADR binding records decisions.** When ADRs are bound, Planet lists every ADR it considered applicable and writes a decision record for each one into the JSON manifest, indicating why it decided to keep or refuse it.
6. **Model-call accounting.** Every model call records the model, the provider, the harness in use, tokens consumed, and cost when the model returns it. A reserved slot holds accounting data even when the model does not return it. Not a Cursor hook.

**Run-level observability** (on the run-level index, not every leaf call): timestamps with durations; parent-child run ID; environment fingerprint; input hashes; human actor on every approval or refusal.

**RCA and inference producers.** Root-cause analysis gets the same manifest treatment (failure path is not exempt). Inference-backed producers that need manifests: proposer, reviewer, confirmer, recorder, planit; also audit, adopt, policy ingest; verify-deep only if it uses an LLM. Deterministic gates (impact walks, rule matching, basic verify) do **not**.

**Why this order.** High foundation: expensive to retrofit after emit volume grows. After the graph so manifests and accounting use real ids. Before precise rewrite and later emit surfaces so new producers inherit the shape.

### 4. Call envelopes

**What.** Every agent/harness call uses a **predefined JSON shape** for that call type. The envelope lists what we can audit: files created / edited / deleted, constraints, data types, and the rest of that call’s contract. Audit the envelope for conformance **immediately**. Anything out of conformance is **abandoned** and we **stop**.

This does **not** replace verify on the files. The envelope can claim files X and the tree can contain Y; the files win. This is an NLC call protocol, not an editor hook.

**Why this order.** High foundation; pairs with harness-agnostic Released work. Before more harness/emit surface so bad calls stop early instead of painting the tree.

### 5. Precise rewrite

**What.** One accepted decision regenerates only the code it touches. Architecture swap (MySQL to Oracle) is an accepted decision plus recompile. Later edits replace those units. That is the no-code-slop rule.

**Dirty predicates.** If a new policy / standard / etc is added but not fully accepted, coded, or otherwise complete, or a similar step can look done without triggering the needed recompile, that work is **dirty**. `/release` **lists the predicate steps** that still have to happen before release. The human is not left to reconstruct the queue.

**Facts after generate.** Facts are bound before generate when we have them. If a new fact comes to light later, we know which code must be regenerated (same dirty / blast-radius path).

**Convert language is not a separate feature.** Two paths, both already implied by other work:

- App already compiling with NLC: accept “output is language X” and recompile. QA as usual.
- App written elsewhere: brownfield it, then emit in the new language, compare original vs new, add goals and constraints as the comparison demands.

A how-to can list those steps. We do not need `./nlc convert-language` unless we later want a wrapper. Language conversion of a foreign app is brownfield, so it waits on brownfield. Architecture (and language) as an accepted decision plus recompile can exist for apps already in NLC without being its own command.

**Why this order.** Before we rewrite ourselves. After the graph (blast radius) and Planet/envelopes (emit already accountable). Dirty predicates ship with this slice.

### 6. Constraints become data types and enforced via code in the running app

**What.** Constraints become **data types** and are **enforced via code in the running app**. A later policy / standard / etc change uses precise rewrite on those units. Adopters bring HIPAA / GDPR / PCI-DSS / FedRAMP packs. The hub does not ship those texts.

**Use cases.** Site “policy-as-code” full job. Policy changes, only the units that policy owns are rewritten. Constraint onboarding (item 1) is how new adjectives and verb bindings arrive.

**Why this order.** Needs precise rewrite. Needed before we trust a self-rewrite of this repo. This is the **running app**, not an NLC compile step.

### 7. Nothing changes except through NLC

**What.** There is no change to anything in the system that is not done via NLC. A hand-prompt is caught and routed into an NLC skill or `nlc` command. Provide routing in an **`/nlc` skill** so prompts can always start there. File verify still catches edits that skipped the skill.

**Why this order.** After envelopes (call protocol) and before self-brownfield, so dogfood is not practiced with a back-door edit path. Complements Released “no hooks” and verify-on-files.

### 8. Brownfield ourselves (first cut) — this is dogfood

**What.** Treat **this** repository like we did not write it. Inventory, plan, apply. Do not cheat by reading our own goals as if that were the import. This is how we learn brownfield: a first cut that works on us, then we refine on later repos until it is actually right.

**As-is source reading (what we used to isolate as “scanners”) lives here**, not as a greenfield extra. If emit is correct, compiled source is already documented. Reading as-is files is for code NLC did not produce. On a first-cut self-brownfield we pretend we did not produce it.

**Use cases.** Prove we can take a real tree without starting over. Install-into-repo is already Released, so we can pin the experiment.

**Why this order.** After import, graph, Planet accounting, envelopes, precise rewrite, constraints as data types in the running app, NLC-only routing, install-into-repo, and no editor hooks. Before we tell customers brownfield is done. Before we write the “rules that have to work together” combining logic, so we see real cases first.

**Why not cheat.** If the tool special-cases “this is the NLC hub, skip inventory,” we did not test brownfield. We tested a shortcut.

### 9. Rules that have to work together, not just fight

**What is already shipped.** Two accepted rules that are a straight contradiction on the **same** thing fail when you accept them. Example: “never return the card number” vs “must export the card number.”

**What this upcoming work is.** Rules that are not a fistfight but both have to be true, including across packs.

**Use case (encryption).** Company policy says encryption must be XYZ. A PCI-DSS pack says it must be ABC. NLC says: these two conflict; they can be resolved by the more stringent encryption. The **human accepts that resolution**, or modifies it and accepts the modification. Same shape if they uploaded corporate policy first and then install PCI-DSS (or a pack that builds the codified constraints): there is an **audit and a resolution process**. They accept the resolutions or edit them and accept their edits. Nothing silent.

**Why this order.** After we have brownfielded ourselves. If we invent the combining rules first, we will be stuck dogfooding inside a guess. Head-on fights-at-accept-time stay as they are.

### 10. Brownfield on other people’s repos

**What.** The same inventory / plan / apply path on trees we did not write, until it is correct. As-is source reading for those languages as they show up.

**Why this order.** First cut on us, then other repos. We do not claim brownfield done from one tree.

### 11. Other languages besides Python

**What.** Emit and check languages other than Python. Companies can adopt NLC in the language they already use.

**Why this order.** This repo is Python; self-brownfield does not need a second language. Convert-language of a foreign app is brownfield plus emit, not a third command. Public pack sharing waits until other languages exist, because companies show up when their language works, and then some of them will want to publish a PCI pack.

**Not bundled with the public pack list.** Packs are not tied to a language. We still sequence pack sharing **after** other languages for the adoption reason above, as two different upcoming items.

### 12. Public packs, signing, and registering with the NLC effort

**What.** A group registers a public key with the NLC effort. We check the email. They upload a signed bundle we can check file-by-file (a signed inventory of every file in that exact bundle) before we list it. We may run security checks. Users should still check what they use.

**Why this order.** After other languages, for the adoption reason in item 11. Not bundled *as the same work* as language emit.

**Problem that must be solved before this ships (not today).** Stolen signing keys and how a legitimate group rotates a key without letting a thief vote in a replacement.

Working sketch (not accepted law):

- A publisher registers an odd number of keys (3, 5, or 7). Any one key may publish.
- Revoking a key, or undoing a published pack, needs a request signed by a **majority of the other keys**. A thief needs a majority, not one laptop.
- The original people can email the NLC effort when something is badly wrong. Humans can freeze listings until it is sorted. Digital first; human-to-human when needed.
- Reputation: a publisher with one key is flagged less secure than one with five. We may later want a way to believe those keys are not all on one laptop. Not designed today.

Different knobs (do not mash them):

- **Stop listing an uploader** (spam / junk). We just do not distribute new bundles. Old signatures still verify as “this key signed that then.”
- **This pack version is withdrawn.** Not the same as banning the person.
- **This key may no longer sign new things** (leak). Old reviewed bundles can remain; new signatures from that key do not.
- **This is still the same group, new keys** (laptop died). Recovery cannot be “the stolen key said so.”

### 13. Finished low-code UI

**What.** A product UI on the same compile path. Until then: commands plus the agent.

**Why last.** We will not know the real surface until the compile path we are actually shipping exists. Building a UI on the current first slices would freeze the wrong shape.

### Also on the thinking list (not sequenced into 1–13)

**`/rca` and constructed producer chain.** RCA already records a process miss (Released). Agents still stop at the emit, or at a plan that a compiler wrote. `/rca` loads the standard; the packet gate refuses a fix that names a non-terminal output. Why this before a new Upcoming number: it is the same job as the Released RCA packet, not a thirteenth product slice. The chain is built from this failure’s evidence; Planit → plan → emit is an example, not the procedure.

**Field-common words.** If a field already has a common word, use that word. Git: **branch**, **commit**, **push**, **merge**, **tag**. Do not call a git branch a "line". Why: invented names hid whether commits were merged. Law: [ADR 0109](../../adrs/0109-field-common-vernacular.md). Sweep: GitHub #193.

Planet tenets, model-call accounting, run-level observability, RCA/producer manifests, call envelopes, NLC-only routing, and dirty predicates on `/release` were promoted into Upcoming 3–7 / item 5 per Stage E acceptance (2026-11-14). Add new unsequenced wants here when they appear; do not leave them only in a draft file.

---

## Milestones

Only slices we are scheduling. Confidence is highest in the next one.

### Next (high confidence)

**Planit sharpening (v0.11.0).** Remaining issues on GitHub milestone `Planit Sharpening - v0.11.0`: grill-me (#145), EGM (#146), master (#142). Why this order: v0.10.0 already took the unused minor for the in-between work (front door, interview GCARR, packet parity, doctor lock, `/rca` chain, ADR 0012 halt, ADR signature list, and Accept+sign of the numbered ADR corpus). Those three issues stay on the next minor. Bind-time ADR 0050 on this tag is the execute-defect preventive (scan-root produce identified by content; X2 refuses emit while unbound), not those three issues. The evidence-file identity pin stays; it tests the Planit path and hash fields, not every byte, so a `source_tree_sha256` refresh does not pretend Planit moved.

**Full requirement import** (Upcoming item 1). Dogfood of this repo is “import our own policy / standard / etc.” That import has to exist first.

Open work: [`TODO`](../../TODO) rows under “full requirement import.”

### After that (medium confidence)

Promote the next Upcoming slice when we are close enough that the reasons will still be true. Next candidates after import are the **trace graph**, then **Planet produce/audit accounting** (high foundation).

### Not a milestone yet

Everything else in Upcoming stays off the milestone list until scheduled. Enabling a named harness is a future milestone of its own; “no hooks” is the default ([ADR 0058](../../adrs/0058-harness-and-model-agnostic.md)).

---

## Outstanding branches

Reviewed 2026-12-21. Open besides `main` and `release/v*` branches: none.

These names were deleted because they do not belong:

- `cursor/adr-scope-release-goal-5ef0`. ADRs 0061–0065 are on `release/v0.10.0` and Accepted on this tag. Do not replay the branch.
- `cursor/planit-identity-install-1afa`. Merged to `release/v0.9.1` as pull request #186 and tagged `v0.9.1`. The identity-lock and keyboard-prompt work is on that release. On this tree the identity-lock law is [ADR 0111](../../adrs/0111-identity-locked-skill-bytes.md).
- `cursor/nlc-planit-identity`. The Planit identity check is already on this release. The branch only added six unchecked task-list boxes about a deleted harness hook. Those boxes were not done.
- `cursor/fitness-binder-debug`. It would rename exempt rule id `0051:L26` to `0051:L25`. The release rule file still says `0051:L26`.
- `cursor/o4-sync-up-review-4623`. An October review packet for the already-shipped v0.3.0 line, including `tools/fitness-sync-up-review-appendix.py`. Not an upcoming feature.
- `cursor/o10-findings-gap-ssot-4623`. `FINDINGS.md` is already the only live gap list. The branch checker would stub the task list and restore October gap markers.
- `cursor/o11-terms-glossary-ssot-4623`. The locked definitions already live in `integrity/LEXICON.md`. The branch would also redefine Goal so it no longer calls verbs.
- `nlc-diagram-info`. Older component diagram. The one kept sentence is in `docs/diagrams/nlc-components.md`: a gate checks the one artifact just generated, and verify is the later compile check.

---

## Questions this file should answer without a new interview

- Why is install-into-a-repo before we brownfield ourselves? Because greenfield apps need a pin too, and a bad self-rewrite must be survivable. (Released; still a dogfood prerequisite.)
- Why is dogfood brownfield on us, not a separate “rewrite from docs while skipping inventory”? Because that is how we learn brownfield without cheating.
- Why are as-is source readers part of brownfield? Because greenfield emit should already document the source.
- Why is convert-language not a feature? Because it is either “accept output language and recompile” or “brownfield then emit in the new language.”
- Why are public packs after other languages but not the same work? Packs are language-agnostic; companies arrive when their language works.
- Why no editor hooks? One rule. Verify on files. Do not marry a harness. Commodity models; RCA NLC before blaming the model.
- Why wait to combine rules that are not head-on fights? So we write that logic from cases we saw on our own tree, including company policy vs PCI encryption, with a human-accepted resolution.
- Why not solve stolen keys today? Signed public packs are not the next milestone. The majority-key sketch and the freeze-by-email path are recorded so we do not start pack signing without them.
- Why “policy / standard / etc” instead of “document”? Document is ambiguous. Interview is the path when there is no policy / standard / etc to import.
- Why two words for decisions? **Accepted decision** is human-accepted law (ADR, kept when superseded). **Chain choice** is an AI pick recorded in the binding. Overlapping encryption between packs is not a silent chain choice; the human accepts the resolution.
- Why not one JSON file for a goal run? Records are tied by ids. One mega-file is not required.
- Why query any relationship? “Where is policy X in the code?” has to walk policy → extraction → constraint → atomic action → code. Only recorded hops.
- Why Planet accounting right after the graph? High foundation; uses graph ids; expensive to retrofit after emit volume grows. Must still become ADR/rules before ship.
- Why run-level observability separate from per-call records? Auditors reconstruct a run; the lean per-call row stays model/provider/harness/tokens/cost; fingerprints and human actors sit on the run-level index.
- Why RCA needs a manifest too? It is an inference-backed record artifact on the failure path; skipping it creates an unauditable hole.
- Why list inference-backed producers? So deterministic gates are not wrapped in fake manifests and inference producers are not exempt.
- Why call envelopes *and* file verify? The envelope is audited immediately; the files can still disagree; files win; stop on a bad envelope.
- Why `/nlc` routing before self-brownfield? No change in the system except through NLC. Hand-prompts redirect. File verify still catches skips. Dogfood should not practice a back door.
- Why dirty predicates on `/release`? So release always lists what is left instead of making the human reconstruct the queue. Spec’d with precise rewrite.
- Why `/release` detect-then-confirm? So invoke uses the in-flight `release/v*` branch, confirms that version, then more work or merge-and-tag. Sitting on that branch is not a tag.
- Why “running app” not “runtime”? Runtime is easy to mix with NLC compile work. The customer’s compiled application while it is executing is the running app.
- Why list outstanding branches if they are not features? So a later merge does not replay an old tree. When the work is already on a release, or the branch must not be replayed, the name is deleted. The section then lists those deleted names and why. There is no open table.
