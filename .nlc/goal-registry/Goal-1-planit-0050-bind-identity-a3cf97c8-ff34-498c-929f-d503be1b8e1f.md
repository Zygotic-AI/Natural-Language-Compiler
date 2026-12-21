---
guid: a3cf97c8-ff34-498c-929f-d503be1b8e1f
n: 1
slug: planit-0050-bind-identity
status: accepted-not-proven
depends-on: []
---

# Goal-1 Planit bind-time content identity for ADR 0050 scan-root produce

Perform the correction: a Planit product statement that writes a path in the ADR 0050 scan is unbound unless that artifact is identified by content only (path, packet fields, digest). A resolvable git commit is not a name for it. Applicability of ADR 0050 is derived from that path, not recalled. X2 refuses emit while unbound. Merge into `release/v0.10.0`.

`blocks-execute` omitted; defaults on.
