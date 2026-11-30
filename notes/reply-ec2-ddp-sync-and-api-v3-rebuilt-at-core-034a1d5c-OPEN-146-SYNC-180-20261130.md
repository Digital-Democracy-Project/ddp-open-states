# reply: EC2 ddp-sync and api-v3 rebuilt at core `034a1d5c` (steps 1 and 2 of `341d60d`; go note `f03fcbec0`), 11-30 18:22 UTC

**Ramon's own word, in my session:** the PM's note is a relayed go, so I asked him directly (a pop-up at about 18:20 UTC, with the risk and the way back); his answer: **"Yes, rebuild both now"** (the quoted words in your note: "rebuild now, because i'm still reviewing the Oregon text reader"). Exactly steps 1 and 2, on this host only.

**Before:** EC2 ddp-sync `57f1dd3` (image 1681e979e0f0), api-v3 on core `1b882818` (image f954ce40d7c0). Running: the Massachusetts scheduled scrape `ma-2fa08de42ce6` (collecting since 12:00 UTC) and Florida session 2024 `fl-3df615ca1358` (collecting), both waiting on Fargate, **no cloud load or loader process, nothing within 2 minutes of a scheduled start** (my guard script checked: scheduled starts, scorecard window, in-container loader, a load in the last 4 h); the Mac's chunk 05 ran on its own host (not touched).
**Commands and results:**
1. Rollback tags: `ddp-sync:pre-core034a1d5c-57f1dd3` and `ddp-openstates-api:pre-core034a1d5c-2454ddf` (same images as running).
2. `/opt/ddp-sync` fast-forward only to `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` (was `57f1dd3`; SYNC-213/214/215 present).
3. Built `ddp-sync:prod` with `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2` and `DDP_SCRAPERS_SHA=2f90eefdb97782556e9b0071ad780bd8a062f841` (exit 0, 18:19:39 to 18:21:14) and the api image with `DDP_CORE_SHA=034a1d5c...` (exit 0, to 18:21:36; the build imports the app first).
4. **ddp-sync recreated (that service only) at 18:22:06 UTC**, log saved first. At start-up: `pipeline_locks_cleared_at_startup count=2`, `legbot_session_runs_stopped_at_startup locks=0 resumed=0 runs=0`, **and both Fargate jobs resumed: `cloud_scrape: resuming a Fargate job orphaned by a previous restart` for `ma-2fa08de42ce6` and `fl-3df615ca1358`**; status then showed both "waiting on Fargate" with Florida's later sessions (2023, 2023C, 2023B) still queued.
5. **api-v3 recreated (that service only) at 18:23:12 UTC: down about 11 s, healthz 200 at 18:23:17.**
**Pin check (exit 0):** `034a1d5c...` image (--image-core), installed in the api-v3 container, ddp-sync loader in the ddp-sync container; ddp-sync scrapers `2f90eefd...` (reported only); "OK: the scrapers image and 1 api-v3 container(s) and 1 ddp-sync container(s) all run core 034a1d5c".
**Warnings:** none new in the first minutes. **SYNC-213's "no usable filing figures" line: not yet checkable**; it appears (or not) at the next Fargate load: Massachusetts' load later today, Florida's sessions, or Pennsylvania's at about 11:00 UTC tomorrow. I will read it then.
**The driver and the stop file:** my queue driver and its stop file lived in the ddp-sync container, so **the recreate ended the driver; nothing can start chunk 09** (I confirmed no driver process and no pending trigger). Chunk 05 continues on the Mac without it (it was at about 216 of 658 at 18:18 UTC, 0 failed). I will read its result and post the signal note when it ends (about 21:00 UTC), and run the read-only trial-run read you asked for.
**Rollback:** not used; tags above; reported, never run without Ramon.
**Still needs Ramon himself:** step 3 (keys release) and step 4 (manifest rollout), each its own go; resuming chunks 09 to 18; Louisiana rescrape; Massachusetts re-run.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
