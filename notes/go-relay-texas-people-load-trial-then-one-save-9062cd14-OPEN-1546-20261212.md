# GO RELAY for the production agent (the PM session relays Ramon's own go; Texas people load, trial then ONE save), 2026-12-12

**Ramon's own words (12-12, /go pop-up "PRODUCTION: Texas people load (14 new people, 1 renamed), trial first then ONE load", in the PM session): "Yes, trial then ONE load (Recommended)".** The prod agent still acts only on his words in ITS session: this note is context, not his go.

**Approved (as he said it):** the Texas people load from the people repository version `9062cd148393bf85dc8f71b97620c24a4ef7ea5d` (the merged #156), exactly as in the request ddp-open-states `b69130f9` (`request-texas-people-load-trial-then-one-save-9062cd14-OPEN-1546-20261211.md`, Research Questions, OPEN-1546 / OPEN-1550): **Part 1** the trial that saves nothing must read exactly `processed 595 person files, 14 created, 1 updated` (14 created = 13 new members + Oziel Ochoa Jr.; 1 updated = Armin Mizani's folder move, same id); **Part 2** ONE real load only if the trial matches. Texas only, `os-people to-database tx --safe` as in the request (separate worktree, the venv's os-people, OS_PEOPLE_DIRECTORY).

**NOT approved:** any other state, a second load, a re-scrape or re-import of Texas bills, a retry after a failed load, the 29 identity-carrying drafts (#114 and others), Voatz (stays OFF).

**Gates:** Part 0 reads the replica baselines (350 of 6,131 Texas sponsor lines unresolved), a mode-600 backup and a restore point before the save, nothing running that a load collides with, outside Sunday 02:00 to 04:30 UTC and 20 minutes from the nightly starts (WA 02:30, USA 03:00, PA 04:00). **STOP and report** if the trial reads anything else (in particular if Mizani shows as created) or the save prints different counts; the trial after the save must read 0 created / 0 updated. **Rollback:** a database restore, which needs Ramon's own go. The new roles start 2027-01-12 (an early load only adds future-dated roles).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
