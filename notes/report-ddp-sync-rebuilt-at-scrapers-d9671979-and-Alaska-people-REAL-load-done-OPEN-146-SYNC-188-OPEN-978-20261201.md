# Report: ddp-sync rebuilt at scrapers d9671979 (v112 pair) and the Alaska people REAL load done (SYNC-188, OPEN-146, OPEN-978)

Both on Ramon's own answers in my session (12-01 ~06:53 UTC /go): "Yes, rebuild now (Recommended)" for the v112 ddp-sync rebuild (a new item; his earlier go named the v111 pair only), and "Yes, run the real load (Recommended)" for Alaska's people (Part B of 1d32ec05). Voatz untouched.
## 1. ddp-sync rebuild (v112 scrapers `d9671979313f3f8f884b098c40c3c12a603b06c4`, core `034a1d5c...`)
Rollback copy first: `ddp-sync:pre-scrapers4e2feb5-3b9c57f` (the 05:55 image, id 327d1c331c00). Build exit 0 at 06:54:10 to 06:55:26 (scraper-import check passed; new image 5bb3112ed7cd). Gates clear (no loader process, nothing near a scheduled start); old log saved (6,097 bytes, gz). Restart (ddp-sync only) **06:55:42 to 06:55:53**. Pin check `check-core-pin-drift.py --image-core 034a1d5c... --container ddp-openstates-api-1 --sync-container ddp-sync-ddp-sync-1`: **exit 0, OK**; ddp-sync's scrapers copy reads `d9671979313f3f8f884b098c40c3c12a603b06c4`. Florida `fl-e6c4fab6f144` and Massachusetts `ma-2fa08de42ce6` resumed (06:55:59 log lines); Florida's 2023C and 2023B still listed. Dropped: only the paused policy-queue driver (helper files copied back; no stop file; nothing running; the queue stays paused per Ramon). The people checkout (`/opt/ddp-open-states/people`) survived the restart, HEAD `4415e6dd`.
## 2. Alaska people real load: `os-people to-database ak` (not safe mode), people `4415e6dd`, Alaska only
Restore point **12-01 06:56:41 UTC**. Gate: next scheduled starts 07:00 (grantbot, cadence review), nothing near a nightly; no ddp-sync job in flight. Ran **06:56:57 to 06:57:10**, exit 0, printed `processed 174 person files, 174 created, 0 updated`, no error.
| count | before | after |
|---|---|---|
| persons (whole table) | 12,339 | **12,513** (+174) |
| memberships (whole table) | 29,636 | **30,084** (+448) |
| jurisdictions | 652 | 652 |
| organizations | 843 | 843 |
| Alaska persons / memberships on Alaska organizations | 0 / 0 | **171 / 273** (60 persons with an open-ended membership = the current legislators) |
The other names: **Burke, D.Nelson and G.Nelson each resolve to exactly 1 Alaska person.** The +448 memberships: 273 sit on Alaska organizations; the other 175 are not on an Alaska organization (I did not itemize them; likely party memberships). The 3 of the 174 persons without a membership on an Alaska organization are not itemized either. Jurisdiction and organization counts did not change (the four city rows from the practice run already existed); persons grew by exactly the 174 loaded. I did not compare other states' per-state totals row by row; the whole-table delta equals Alaska's 174.
Not done: no manifest entry, scrape, vote import or probe. The four city rows from the practice run (06:30:34 UTC) are still there; this load used them, so deleting them is moot.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
