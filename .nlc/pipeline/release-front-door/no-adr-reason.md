# No ADR, reason

This Planit implements the standing `/release` flow already written: change branches → `release/<semver>` → `main` → tag that same version. On invoke, detect in-flight `release/v*`, confirm that version, create if needed, then more work on this line or merge-and-tag. Pause after create is allowed.

ADR 0061 stays the checklist once you are on the line (version from the branch name; first item names open milestone issues). ADR 0044 and ADR 0048 stay the trunk and the executable shape.

No new decision. If execute finds a new decision, stop and write an ADR then.
