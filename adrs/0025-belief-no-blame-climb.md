# [ADR](../docs/TERMS.md#adr) 0025 — Belief: no blame, climb upstream, buck stops here

- Status: Accepted
- Decision-point: rca-depth
- Date: 2026-09-22
- Revision: 3
- Amended-by: [ADR 0061](0061-release-in-seven-steps.md) (revision 2)
- Deciders: Human manager
- Class: F (process)
- Corpus: nlc

## Context

[`docs/nlc/compiler/MANIFESTO.md`](../docs/nlc/compiler/MANIFESTO.md) now states the belief layer. Unbound manifesto text is not a [rule](../docs/TERMS.md#rule). [ADR](../docs/TERMS.md#adr) 0024 is the factory spine. This [ADR](../docs/TERMS.md#adr) reduces the belief to if/then so RCA cannot stop at “the agent” or at a local environment tweak.

No new **R** id (R27). Rules live in [`rules/nlc-0025.json`](../rules/nlc-0025.json).

## Decision

1. No-blame — [ADR 0073](0073-rca-no-blame.md).
2. **[RCA](../docs/TERMS.md#rca) depth (this file).** Climb as far upstream as you can. Stop at the NLC repo boundary. When the fix looks like it belongs further upstream, make the offer: **(a)** wait for the change to come downstream, **(b)** write that up and go ahead and make the local change, **(c)** something else. The RCA names the level that failed: principle, policy, standard, rule or codified constraint. `validate-rca-packet` fails a packet that does not record the boundary stop, or that claims work beyond this repo without `upstream_offer` a, b, or c.
3. Fix at the failed level — [ADR 0074](0074-rca-fix-at-failed-level.md).
4. Patching emit — [ADR 0075](0075-rca-patch-emit-is-defect.md).

## Consequences

- Manifesto Belief section is the prose home.
- v1 binder: this ADR + `rules/nlc-0025.json` + [`integrity/schemas/rca-packet.schema.json`](../integrity/schemas/rca-packet.schema.json) + [`tools/validate-rca-packet.py`](../tools/validate-rca-packet.py) (`fitness-adr-0025-rca-packet.py`).
- `tools/validate-rca-packet.py` refuses a packet with no `failed_level`, no `domain_definition` (path and sha256), a `fix.level` below `failed_level`, or a `fix` that adds more than it retires without `fix.exception` (an owner-signed `.approval.asc` for that RCA record). `fitness-adr-0025-rca-packet.py` runs it on every `docs/rca/*.packet.json` recorded on or after 2026-11-21 and on the known-bad specimens in `examples/rca-packet-net-additive/`, inside `./release validate`.
- Related: [ADR 0024](0024-nlc-factory-spine.md).

## Rejected

- Blame the last session.
- Treat a local env fix as root.
- Two manifesto files.
