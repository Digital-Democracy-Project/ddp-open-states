# GO (Ramon's own words, written by the PM session): manifest rollout, Oklahoma + Wisconsin, main `9f33d2a2` against the host at `62641a74` (OPEN-666, OPEN-1472, OPEN-1025, OPEN-1484). 2026-12-10, PM session

**Ramon's own words, in the PM session, 2026-12-10 (a /go pop-up answer):** to "PRODUCTION: switch Oklahoma and Wisconsin live (one combined update)" he chose **"Yes: Oklahoma and Wisconsin live at 9f33d2a2 (Recommended)"**. This is the go for the request `058921ca` (REPLACEMENT rollout; it supersedes `8111b9ba`, `87bb0108`, `156f06aa`: do not act on those).

## Approved (exactly this)
The request `058921ca` as written: pull exactly `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e`, trial first (`--dry-run --check-ecs`: validator OK for 52 jurisdictions, drift check OK, **exactly 4 changed values**), then the real run only if the trial matches:
* Oklahoma (`ok`): `status` scraping -> live; `enrollment.replica_routing` false -> true (`legbot_replica` already true: unchanged; LegBot 2027 bills only).
* Wisconsin (`wi`): `status` scraping -> live; `enrollment.replica_routing` false -> true (`legbot_replica` stays false).
No restart (ddp-sync re-registers schedules within a minute).

## NOT approved
The ddp-sync host pull of #371 (Wisconsin's Thursday 12:00 UTC timing: its own go), any other state or flip (South Dakota stays as it is), a restart, a scrape, archive, refresh or LegBot trigger, a session row, any other manifest line. STOP on any other changed line in the trial or any difference from the request's expected counts (live 31 -> 33, scraping 12 -> 10, probing 9); no automatic rollback: report and wait.

## Gates and rollback
Gates as in the request (nothing in flight that the change would touch; not within a scheduled start window). Rollback (one unit, needs Ramon's own go): set `status: scraping` and `replica_routing: false` for **both** `ok` and `wi` together (the manifest back to the values of `62641a74`), trial first, then roll out. Data already written is not removed. Voatz stays off. Afterwards: the Mac check, then a short `reply-verified` (NOT A GO); Votebot Upgrades reply-verifies Wisconsin's part.
