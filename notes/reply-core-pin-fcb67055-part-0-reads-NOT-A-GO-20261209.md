# REPLY (Part 0, read only, nothing started): the combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (request 12fc49c; OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025, OPEN-990). 2026-12-09 ~18:45 UTC (Wednesday), prod agent

Reads only. No go exists for this pin; **Parts B and C have not started**: no build, no swap, no tag, no restart. I have not re-resolved the pin from GitHub (I have no fetch of core here); the dev's step before the go.

## 0a. Live core records
* `check-core-pin-drift.py --print-image-core` needs `--image <ref>` (the live ECR tag), which this host cannot read, so I used `--image-core d09c2c4cb3512d258638f42eefb941965390be94` as in all earlier runs. **Exit 0**: `d09c2c4cb3512d258638f42eefb941965390be94` installed in `ddp-openstates-api-1`; the same in the ddp-sync loader; ddp-sync's scrapers record `527e52e21dd392e9fd763414abd02e1d3e20f926` (reported only). All three are the live pin; `#262` is not in it.
* In core `d09c2c4c` itself: 0 files mention `clean_wv_text` (#263 absent), 0 mention `OPEN-1470` in `wv.py` (#264 absent), and `openstates/ddp_states/wi.py` is not a file at that version (the Wisconsin change is not there).

## 0b. In flight (18:45 UTC)
Nothing: no `pipeline` start in the last 30 minutes (last end: Tennessee, 17:31:43), no ddp-sync job in the last 10 to 12 minutes, `aws ecs list-tasks` on the scraper cluster returned 0 running tasks, no unfinished LegBot request in the broker (newest 12-06 21:39, done). The Mac's LegBot state is not visible from here.

## 0c. Next starts, from the live timing yaml (24 keys) and the cadence
* **12-10:** wa 02:30, usa 03:00, pa 04:00 (nightlies). **az is on the nightly cadence at 12:00** since 12-06 (see my Arizona reply `ea441bd`; the 12-07 start was missed after a restart).
* **Weekly 12:00 slots:** ma Monday; ar, ut, va Tuesday; az, nc Wednesday; la, ne Thursday; al, ga Friday; nv, or Saturday.
* **Sunday 12-13 from 02:00:** ak, fl, ia, md, mi, mn, mt, ok, sd (Minnesota's watermark deadline is that same 02:00Z).
* Nothing is scheduled between now and 12-10 02:30 UTC except az's nightly at 12:00 (done today).

## 0d. The api-v3 checkout and the scrapers sha
* api-v3 checkout on the host: **`3022a0b5a01d077fcbb30b1037d228e7dd032ecd`**, as expected; the running api-v3 image `ddp-openstates-api:local` was built 12-09 03:23:35 UTC.
* ddp-sync was last built with scrapers **`527e52e21dd392e9fd763414abd02e1d3e20f926`** (what the pin script reports; the 12-09 core rebuild).

## 0e. The host manifest and West Virginia's cleaner
The host manifest (`783cc6c0`) **does not carry** the `wv` entry from #683: `wv: quality.diff_cleaner: none` (`# NEEDS HUMAN REVIEW`). Whole-main (`92ebf822`) is 17 added / 1 removed over the host, including the one `wv` line.

Not authorized and not done: everything under "Not authorized" in `12fc49c`. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
