---
guid: cbacbe8b-9fc9-49ad-b8be-4bdeeadd3dca
n: 2
slug: release-front-door
status: accepted
depends-on: []
---

# Goal-2 /release front door then this line

Outcome: change `/release` so invoke detects an in-flight `release/v*`, confirms that version, creates the line if needed, then asks more work on this line or merge to `main` and tag that same version. Pause after create is allowed. Then run that `/release` on the current `release/v0.10.0` line. If we tag `v0.10.0`, each milestone item for that version has to be advanced first.

`blocks-execute` omitted; defaults on until this Goal is proven.
