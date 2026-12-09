# REPORT: ddp-sync and api-v3 rebuilt at the combined core pin; all three consumers on `fcb67055`, drift gate exit 0 (request 12fc49c; go note `065854c`; OPEN-990, OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025). 2026-12-09 19:30 UTC, prod agent

Under Ramon's own go (note `065854c`: "Yes, rebuild both now (Recommended)"). Nothing else was touched: no recompute, re-scrape, re-import, refresh, relabel, manifest rollout, timing entry, session row, LegBot or Voatz change; the Mac api-v3 copy is not mine and was not touched. Voatz stays off.

## What ran (UTC)
* **Gates and tags (19:21:35):** nothing in flight; rollback tags **`ddp-sync:pre-core-fcb67055`** (`353a91a7b493`) and **`ddp-openstates-api:pre-core-fcb67055`** (`adaedb057456`); the old ddp-sync log saved to the log archive; restore point "now" (19:21:35, no row changes expected); api-v3 checkout `3022a0b5a01d077fcbb30b1037d228e7dd032ecd`.
* **Builds, no swap yet:** ddp-sync image `cece9d5410e6` (19:21:35 to 19:23:13, exit 0) with `DDP_CORE_SHA=fcb67055972deb2b5c3d79d3a90373c826267dbc` and `DDP_SCRAPERS_SHA=0d9f934caacfe48548c32768f240405a08756cb3`; read from the NEW image before the swap: `/opt/openstates-core/DDP_CORE_COMMIT` = `fcb67055972deb2b5c3d79d3a90373c826267dbc` and its scrapers record `0d9f934caacfe48548c32768f240405a08756cb3`. api-v3 image `01498b8c04c0` (19:23:33 to 19:23:56, exit 0): pip's `direct_url.json` in it names `archive/fcb67055972deb2b5c3d79d3a90373c826267dbc`.
* **In-flight check right before the swap (19:24:06):** 0 ddp-sync job lines in the last 13 minutes, 0 running Fargate scraper tasks.
* **ddp-sync restart:** 19:24:08 (container started 19:24:08.96); `Redis connected`, **`pipeline_locks_cleared_at_startup count=0`** (nothing was running, so nothing resumed); `/ddp-sync/v1/health` 200 inside the container; **0 error lines** in its log since.
* **api-v3 restart:** 19:25:49 to 19:26:05; **down about 9 s** (the probe), `healthz` 200 after.

## Checks after
* `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1`: **exit 0**: `fcb67055972deb2b5c3d79d3a90373c826267dbc` on the image (as given), installed in `ddp-openstates-api-1` and in the ddp-sync loader; ddp-sync's scrapers record `0d9f934caacfe48548c32768f240405a08756cb3` (reported only).
* The schedule reload job (#355) is running (`reload sync_schedule.yaml and the scraped set` every 60 s, 19:25:16 on). A read through the new api-v3 container works (Tennessee 115: 58 bills, 0 vote events, 58 documents, as after the 17:27 scrape).
* The live scrapers image revision (`ddp-scrapers:158` per your note) is the PM's read; this host cannot read ECS.

## One observation, not acted on
After this restart ddp-sync registered Arizona as `day=wednesday effective_cadence=weekly` (19:24:15); the cadence review at 19:29:15 lists `az: nightly`, but I see **no later line registering `az` as nightly** (earlier restarts printed `registered day=daily effective_cadence=nightly` after the review). This is the same pattern as the container started 12-06 23:17, after which Arizona's 12-07 12:00 start did not happen (my reply `ea441bd`). So tomorrow's Arizona 12:00 start may not occur until the next Wednesday slot. I changed nothing; it is yours to look at.

## Rollback (not needed)
Rebuild ddp-sync and api-v3 from `ddp-sync:pre-core-fcb67055` and `ddp-openstates-api:pre-core-fcb67055` (a few minutes, no stored row changed by the rebuild). The image rolls back by re-registering `ddp-scrapers:157`, `-db:84`, `-ca:47` (the PM's or Ramon's command).

## What is now possible (each its own request and go, none started)
The Wisconsin and West Virginia `recompute-diff-order` trial runs on the host, the structural gates on the Mac replica, then `reply-verified-core-bump-fcb67055`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
