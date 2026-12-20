# RCA packet (ADR 0025)

Machine-checkable record for a certified [RCA](../TERMS.md#rca) that names an **unsuitable process**, not an agent or human as the cause ([ADR 0025](../../adrs/0025-belief-no-blame-climb.md)).

## Shape

- Schema: [`integrity/schemas/rca-packet.schema.json`](../../integrity/schemas/rca-packet.schema.json)
- Validator: `python3 tools/validate-rca-packet.py <path-to-rca-packet.json>`
- Ok specimen: [`examples/rca-packet-ok/rca-packet.json`](../../examples/rca-packet-ok/rca-packet.json)

## Gate

Default-closed. `RCA_PACKET:MET` only when schema, climb steps, and `repo_touch` (belief / ADR / rule / gate citation) pass.

Packets with `recorded_at` on or after 2026-12-19 also require `producer_chain`: ordered `{output, producer}` rows, linked so `producer[i]` equals `output[i+1]`. `fix.adds` must name the last `producer` (the terminal process), not a chain `output`. Skip-list growth is refuse (NLC-0025-04): `fix.adds` adds a named member to a skip / completeness / landmine set and `fix.retires` retires only the previous membership. Invoke RCA through [`/rca`](../../.agents/skills/rca/SKILL.md). Known-bad specimens: [`examples/rca-packet-net-additive/kb3-nonterminal-fix.json`](../../examples/rca-packet-net-additive/kb3-nonterminal-fix.json), [`examples/rca-packet-skip-list-growth/kb-skip-list-growth.json`](../../examples/rca-packet-skip-list-growth/kb-skip-list-growth.json).
