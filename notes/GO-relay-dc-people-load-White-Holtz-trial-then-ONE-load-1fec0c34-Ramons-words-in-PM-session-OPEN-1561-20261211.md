# GO RELAY for the production agent (the PM session relays Ramon's own go; D.C. people load of White + Holtz, trial then ONE load), 2026-12-11

**Ramon's own words (12-11 ~05:15 UTC, /go pop-up "PRODUCTION: D.C. people load (White and Holtz), trial first then ONE load", in the PM session): "Yes: trial then ONE load (Recommended)".** The prod agent still acts only on his words in ITS session: this note is context, not his go.

**Approved (as he said it):** the D.C. people load from the people repository version `1fec0c34590aed3794d2a2ff22a9ae026c655d90` (merged #159), exactly as in the request ddp-open-states `e33d3ac7` (`request-dc-people-load-trial-then-one-save-1fec0c34-OPEN-1561-20261212.md`, Research Questions, OPEN-1561): **Part 1** the trial that saves nothing must read `processed 35 person files, 1 created, 2 updated`, one merge line, `ran in safe mode, no changes were made`; **Part 2** ONE real load only if the trial matches; the repeat trial after it must read 0 created / 0 updated. D.C. only.

**NOT approved:** any other state, a second load, the D.C. veto-override re-import, a D.C. re-scrape, a stage recompute, a retry after a failed load, Voatz (stays OFF).

**Gates:** Part 0 baselines (Holtz 0 rows, Felder 0 name rows), a mode-600 backup and a restore point before the save, nothing running that a load collides with, outside Sunday 02:00 to 04:30 UTC and 20 minutes from the nightly starts. **STOP and report** if the trial shows created other than 1, updated other than 2 (Felder and White), White as created or his membership removed, any "went missing" line, other or more than the one merge line, any error or anything outside D.C. **Rollback:** a database restore, which needs Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
