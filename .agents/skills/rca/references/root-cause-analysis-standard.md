# Root cause analysis (RCA) standard

Implements: rca-depth

**Depth** is ADR 0025 (`adrs/0025-belief-no-blame-climb.md` in this hub): climb a constructed producer chain to the terminal producer within our control, stop at the NLC repo boundary, then the (a)/(b)/(c) offer. This file is how to run an RCA, not a second owner of depth.

Normative rules for finding **one preventive change** after a failure — in **this vault**, in **consumer repositories**, and in **agent sessions** compiled from vault prompts and skills.

**Invocation:** [`../SKILL.md`](../SKILL.md) (`/rca`). This file is the SSOT. Do not keep a second procedure under Planit.

**Core question (required output):**

> What **one** deterministic, actionable thing, if it were different, would have **prevented this error condition from arising**?

**Related:** [`../../planit/references/lean-operating-principles.md`](../../planit/references/lean-operating-principles.md) (jidoka — stop and fix at source), [`../../planit/references/agent-failure-modes-and-meta-prompt-patterns.md`](../../planit/references/agent-failure-modes-and-meta-prompt-patterns.md) §7 (verification failures), [`../../planit/references/domain-first-authoring.md`](../../planit/references/domain-first-authoring.md) (where preventive fixes belong), [`../../planit/references/knowledge-change-review-standard.md`](../../planit/references/knowledge-change-review-standard.md) (vault durable writes after RCA).

---

## 1. When to run RCA

Run RCA **before** declaring a failure handled, **before** passing work downstream, and **before** treating a workaround as done.

| Trigger | Examples |
| ------- | -------- |
| **Failed gate** | CI red, validator non-zero exit, link check failure, pre-commit hook failure |
| **Recurring defect** | Same class of failure twice in a sprint or branch |
| **Incident** | Production or customer-impacting error, security event, data integrity issue |
| **Regression** | Behavior that worked on a prior commit or release |
| **Agent/session stall** | Repeated fix attempts without passing verification |

**Skip RCA** only when the failure is **trivial and fully understood** (typo in an uncommitted local edit you just fixed) — still state the one preventive change in chat in one sentence.

**Do not ask for a signature to start.** Investigating does not need a signed manifest, a clearsign, or any other human signature. A signature is only the owner clearsign of `integrity/gate-set-baseline.manifest.sha256` after checker bytes change, a per-file signature when an accepted architecture decision's bytes change, or `Released-by:` when a product tree ships.

---

## 2. Terms

| Term | Meaning |
| ---- | ------- |
| **Error condition** | A **bounded**, **reproducible** description of what went wrong: observable signal, failing command, exit code, log excerpt, or incident symptom. Not a judgment ("bad code"). |
| **Symptom** | What you noticed first (red CI, exception, user report). May differ from the earliest preventable point. |
| **Contributing factor** | Something that made the failure more likely or worse; **not** sufficient alone to answer the core question. |
| **Root (the one thing)** | The **single** change, at the level that failed (principle, policy, standard, rule or codified constraint), that would have made this error condition impossible under the same inputs and environment, judged against the area's written target and retiring what it replaces, per §3 (ADR 0025). |
| **Output defect** | The failing artifact you see first: code, YAML, config, test result, deployed state. A **symptom** until upstream process is ruled out. |
| **Process defect** | A flaw in **how** work is produced: standard, prompt, skill, validator, playbook, template, gate, or handoff. Often the true root when agents or pipelines generated the output. |
| **Producer chain** | Ordered pairs `{output, producer}` built from **this** failure's evidence. Not a stored list of named rungs. RCA walks the chain **away from the symptom**. |
| **Terminal producer** | The last `producer` in the chain: the highest process in **this** chain that accepted unbound, ambiguous, or conflicting input and still let work proceed. |

---

## 2.1 Process before output (normative)

**The root cause of a defect is not found in the output. It is found in the process that produced it.**

When work was generated, scaffolded, or guided by prompts, skills, standards, validators, or playbooks:

1. **Bound the output defect** with evidence (file, command, log).
2. **Name the producer** of that artifact (skill, prompt, standard, validator, script, plan, harness instruction).
3. **Name the producer of that producer.** Repeat. The chain is constructed from evidence for **this** defect. Do not load a fixed ladder (emit → plan → Planit → interview) as the procedure. That sequence is **one example** (§2.3).
4. **Apply the stop test (§2.2).** Do not select the one thing until it passes.

### Reject output-only roots when process is controllable

Do **not** accept "fix this file" as the final answer when an upstream standard, skill, prompt, or validator could have prevented the class of error — unless you document why upstream prevention is infeasible.

---

## 2.2 Stop test (mandatory)

You may stop only when the candidate process is **not** itself an output of another process we control.

Complete:

> The one thing changes **`{terminal producer}`**. That process is not an output of another process we control, because **`{evidence}`**.

Fail the test (keep climbing) when:

- The candidate is generated code, a lock file, a PR, or any other emit.
- The candidate is a **plan, packet, or produce package** that a compiler/orchestrator wrote.
- The candidate has a named producer in this session (skill, prompt, standard, harness SOP, dashboard switch) and that producer is in team control.
- The candidate's operating mechanism is **local recovery of a remaining global process loop**: (a) calculate skip (b) catch the miss (c) add that instance to a skip / completeness / landmine list (d) calculate again; or a planned operating model that is let-the-class-fail-then-reactively-resolve. Climb until the one thing retires that loop. A landmine row may remain as detection. It cannot be the one thing.

Pass the test when one more climb would leave the process that should have **forced resolution** of unbound, ambiguous, or conflicting input (often intake for compile work; a harness control when the process that ran is a Cloud instruction; a fitness landmine when the missed scenario was never required).

---

## 2.3 Example only (not the procedure)

One defect class: Planit wrote a plan; execute wrote code; the code is wrong.

| Output | Producer |
| ------ | -------- |
| Code | The plan |
| The plan | Planit |
| Planit instructions | Interview / intake |

Stopping at "fix the code" fails §2.2. Stopping at "fix the plan" fails §2.2: the plan is Planit's output. If Planit wrote ambiguous or conflicting instructions, the one thing is Planit refusing to proceed until those resolve **or** interview forcing that resolution, whichever is the highest process that accepted the conflict. **Do not treat this table as the chain for every RCA.**

---

## 3. The "one thing" bar

A valid answer must satisfy **all** of:

| Criterion | Test |
| --------- | ---- |
| **One** | Exactly one change — not a list, not "and also." If several changes seem necessary, pick the **earliest controllable** point in the causal chain (§5). |
| **Deterministic** | Under the same preconditions, this change makes the error condition **impossible**, not merely less likely. |
| **Actionable** | A specific artifact or behavior someone can implement: remove or replace a check, fix a script, change a policy or standard, correct a config key, update a validator. A new check or rule counts only if the fix retires at least what it adds, or the owner signs an exception (ADR 0025). |
| **Preventive** | Stops the condition **before** it arises — not only faster detection, logging, or cleanup after the fact. |
| **In scope** | Within team control — not "if the user had not asked for X" or "if the vendor had not shipped a bug" unless the preventive action is a **documented guard** (pin, contract test, feature flag). |
| **Terminal** | Passes the stop test (§2.2). The one thing names the terminal producer, not a chain `output`. |

### 3.1 Reject these as final answers

Do **not** stop RCA on vague or non-preventive labels unless rewritten to a concrete change:

- "Human error" / "miscommunication" / "lack of attention"
- "Need more testing" (without naming **which** test or gate)
- "Misconfiguration" (without **which** key, file, or default)
- "Didn't read the docs" (without **which** doc should be linked, generated, or enforced)
- "Race condition" (without **which** ordering or synchronization change)
- "Legacy code" (without **which** boundary or removal step)
- "Fix the output file" / "patch the generated YAML" / **"fix the code"** (when an upstream process is controllable — see §2.1)
- **"Fix the plan"** when a compiler or skill wrote that plan (§2.2)
- **"Add this instance to the skip / completeness / landmine list"** when that list remains the process (local recovery of a remaining global loop — §2.2)
- "Grandfather the violation" / "add an allowlist exception" for a fixable gap at standard-creation time (encodes debt as policy)
- Nil-check, optional unwrap, or comment-justified guard that **silences a crash or empty case** without removing the condition that made the guard necessary (symptom patch)

Detection-only mitigations (alert, retry, manual checklist) are **contributing follow-ups**, not the root, unless prevention is genuinely impossible — then state why and name the **earliest** detectable gate instead.

### 3.2 Prevention test (mandatory)

Before accepting an answer, complete this sentence:

> If **`{the one change}`** had been in place **before** the failure, **`{error condition}`** could not have occurred because **`{mechanism}`**.

If you cannot complete it with evidence, keep investigating. The `{the one change}` must name the terminal producer (§2.2).

---

## 4. Procedure

Execute in order. Do not skip to fixes before step 6 (the one thing).

1. **Bound the error condition** — Quote evidence: command, exit code, log lines, file paths, timestamps, reproduction steps. Separate **observed** from **inferred**.
2. **Stabilize reproduction** — Confirm the failure is reproducible or document why not (flaky, environmental).
3. **Construct the producer chain** — From the error condition, name `{output, producer}`. Then name the producer of that producer. Repeat. Do not use a stored rung list. Continue until the stop test (§2.2) passes.
4. **State candidate roots** — List at most three candidates; apply §3 to each. Drop any candidate that fails the stop test.
5. **Confirm the surviving mechanism on the reproduction** — Observed evidence, not inference. Do **not** select the one thing until this holds, or document why the failure is unreproducible. The prevention test (§3.2) names that mechanism.
6. **Select the one thing** — Terminal producer; earliest controllable preventive change that passes §2.2 and §3.2.
7. **Place the fix** — See §6 (vault) or §7 (consumer repo).
8. **Record** — Write the RCA artifact (§8). Packets recorded on or after 2026-12-19 include `producer_chain`.
9. **Track one action** — Single owner-visible item; re-run the failing gate or reproduction to verify prevention.

---

## 5. Multiple apparent causes

When several changes seem required:

1. Prefer the **earliest** point, at the level that failed, where a **single** change would have blocked the chain; of those, prefer the one that leaves the fewest rules, checks and state holders.
2. If failures are **independent** (two unrelated defects surfaced at once), run **two RCAs** — do not blend into one vague root.
3. If prevention truly requires a **compound** change (e.g. code + CI), the "one thing" is the **highest-leverage** change at the failed level that would have prevented it before impact, and it retires what it replaces.

---

## 6. Vault maintainer placement (this repository)

After RCA, place preventive work in the **durable** layer first ([`../../planit/references/domain-first-authoring.md`](../../planit/references/domain-first-authoring.md)):

| If the one thing is… | Update first |
| -------------------- | ------------ |
| Org-wide rule or convention | `standards/*.md` → **standard-ripple** |
| Validator/compiler gap | `metaprompts/scripts/` or relevant tooling → re-run validators |
| Domain/product fact | MSG manifest (`/local-msg-domain-pipeline`) |
| Prompt wording only (standard already correct) | `prompts/` bounded region |
| Maintainer procedure | `.cursor/prompts/` or `.cursor/skills/` |

**Durable writes** to `standards/`, manifests, or `vault-intents/` require an accepted **KCR** per [`../../planit/references/knowledge-change-review-standard.md`](../../planit/references/knowledge-change-review-standard.md). Reference the RCA path in the KCR **rationale**.

**Artifact location:** `draft/rca/YYYY-MM-DD-<slug>.md` (use [`rca-record-TEMPLATE.md`](rca-record-TEMPLATE.md)).

---

## 7. Consumer repository / hub placement

| If the one thing is… | Typical placement |
| -------------------- | ----------------- |
| Missing or wrong test/CI gate | Test file + pipeline job |
| Config/secrets contract | Env docs, sample config, validation script |
| Operational gap | `docs/runbooks/` or `RUNBOOK.md` |
| Code defect | Not the one thing while a producer exists — climb (§2.2) |
| Architecture fork | `docs/adr/` |
| Hub process | Skill, standard, packet gate, or harness control named by the terminal producer |

**Artifact location (hub):** `docs/rca/YYYY-MM-DD-<slug>.md`. For severe incidents, also link from `CHANGELOG.md` or the team's incident system — do not duplicate full postmortems unless the user requests.

---

## 8. RCA record (required sections)

Use the template at [`rca-record-TEMPLATE.md`](rca-record-TEMPLATE.md). Minimum sections:

1. **Error condition** (evidence)
2. **Producer chain** (`{output, producer}` rows; per §2.1–§2.2) plus stop-test sentence
3. **Impact / scope**
4. **Timeline** (brief)
5. **Mechanism on reproduction** (confirmed / unreproducible + evidence)
6. **The one thing** (single sentence naming the terminal producer)
7. **Prevention test** (§3.2 sentence completed)
8. **Contributing factors** (optional, non-actionable list)
9. **Preventive action** (one tracked item: owner, path, verification command)
10. **Follow-up** (detection improvements only if prevention is insufficient)

Packets: `producer_chain` is required when `recorded_at` is on or after 2026-12-19. The validator refuses a packet whose `fix.adds` name a chain `output` instead of the terminal `producer`.

---

## 9. Agent behavior

1. When the human types **`/rca`**, read [`../SKILL.md`](../SKILL.md) then this file. Do not improvise from chat memory or a user-store bullet.
2. On **non-zero verification** or **repeated fix failure**, run §4 through **confirm mechanism** (step 5) before claiming the one thing.
3. Present the **producer chain**, **stop test**, **one thing**, and **prevention test** in chat even when not writing a file.
4. Do **not** substitute RCA with symptom patches (retries, broader try/catch, weakened assertions, nil-guards that silence crashes) without naming why prevention was infeasible.
5. After preventive change, **re-run the original failing command** or reproduction.

**Building block** (for prompts and skills):

```markdown
## Root cause (required on failure)

When a gate fails or the same defect appears twice:

1. Bound the **error condition** with evidence (command, exit code, log excerpt).
2. Construct the **producer chain** (§2.1): `{output, producer}` then the producer of that producer. Not a stored ladder.
3. Apply the **stop test** (§2.2). "Fix the code" and "fix the plan" fail when those are outputs.
4. Answer: **What one deterministic, actionable thing, if it were different, would have prevented this error condition from arising?** Name the **terminal producer**.
5. Complete the **prevention test**: "If {change} had been in place before the failure, {condition} could not have occurred because {mechanism}."
6. Implement or track **that one preventive action**; re-run verification.
7. Write `docs/rca/YYYY-MM-DD-<slug>.md` (hub/consumer) or `draft/rca/YYYY-MM-DD-<slug>.md` (vault) when the failure is non-trivial.

Reject vague roots (see root-cause-analysis-standard §3.1). Invoke `/rca`.
```

---

## 10. See also

- [`../SKILL.md`](../SKILL.md) — `/rca` invocation
- [`../../planit/references/lean-operating-principles.md`](../../planit/references/lean-operating-principles.md) — Jidoka
- [`../../planit/references/repository-governance-standard.md`](../../planit/references/repository-governance-standard.md) §10 — Incident readiness
- [`../../planit/prompts/review/conduct-root-cause-analysis.md`](../../planit/prompts/review/conduct-root-cause-analysis.md) — pointer to `/rca`
