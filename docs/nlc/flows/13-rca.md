# RCA

**Summary**

A non-trivial compile failure is recorded as a process miss, and the fix goes back into the interview or the decision before the compiler regenerates.

**Paragraph**

When planit fails and the miss is not trivial, the run stops and `/rca` records which process was wrong. The packet names that process, not a person. The producer chain is built from this failure’s evidence; the gate refuses a fix that names a non-terminal output (the emit, or a plan a compiler wrote). The flow then returns to the interview or to binding, and generation runs again from the corrected record. The concept graph links the audit to the packet and the packet back to the interview, which is this return path.

**Graph**

```json
{
  "nodes": [
    {
      "id": "audit",
      "type": "concept",
      "label": "Audit"
    },
    {
      "id": "rca-packet",
      "type": "artifact",
      "label": "RCA packet"
    },
    {
      "id": "interview",
      "type": "process-step",
      "label": "Interview"
    },
    {
      "id": "planit",
      "type": "process-step",
      "label": "PLANIT"
    }
  ],
  "edges": [
    {
      "from": "audit",
      "to": "rca-packet",
      "kind": "produces"
    },
    {
      "from": "rca-packet",
      "to": "interview",
      "kind": "allows"
    },
    {
      "from": "interview",
      "to": "planit",
      "kind": "allows"
    }
  ]
}
```
