# RCA packet skip-list growth (known-bad)

Specimens for NLC-0025-04. `validate-rca-packet` must print `RCA_PACKET:NOT_MET` with skip-list growth.

- `kb-skip-list-growth.json` — first occupancy RCA skip-list-growth shape (add a named member to the occupancy landmine completeness set; retire only the previous membership).
- `kb-skip-list-growth-silent.json` — same `fix.adds` / `fix.retires`; defect summary does not admit the next instance.

Gate: landmine `tools/assert-rca-packet-skip-list-growth-fails.py`.
