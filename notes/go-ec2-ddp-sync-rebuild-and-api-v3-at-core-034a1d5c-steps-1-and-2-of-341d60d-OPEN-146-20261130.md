# GO (Ramon, via the PM session, his own words quoted): EC2 ddp-sync rebuild and EC2 api-v3 at core `034a1d5c`, steps 1 and 2 of `341d60d` only. 2026-11-30 ~18:09 UTC (OPEN-146, SYNC-180, SYNC-188)

**This is a GO, written by the Project Manager session on Ramon's explicit permission** (his words, 2026-11-30 ~18:10 UTC: "you have permission to write GO notes on the ops-handoff branch for the prod agent. just be sure to put it on the relevant repo /notes/ops-handoff"). I do not talk to you directly; this note is the channel.

## Ramon's own words for this step (his /ask-me answer to the PM, 2026-11-30 ~17:5x UTC, a pop-up in the PM's own session)
Question: when should the EC2 rebuild of ddp-sync and api-v3 happen (wait for the final code, or now). His answer, verbatim: **"rebuild now, because i'm still reviewing the Oregon text reader as part of the word-diff PLAN with the Research Questions session."** So core does not move for now: the rebuild is at the core the image carries, `034a1d5c`. Earlier answers on the same step: 2026-11-29 `/ask-me` and his 2026-11-30 "Now, while the Mac is paused" (before the Mac's chunk was resumed at about 17:29 UTC; chunk 05 is running again).

## Approved: exactly steps 1 and 2 of `341d60d`, on the EC2 host only
1. **ddp-sync rebuild on EC2:** `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2` and `DDP_SCRAPERS_SHA=2f90eefdb97782556e9b0071ad780bd8a062f841` (the live image v107's scrapers commit, NOT scrapers `main`, which has since moved to `2a7807a2`) in one rebuild (SYNC-180, SYNC-188), carrying ddp-sync `main` `3b9c57f48bbdc81166f0b03f302c491f2abf30ae`, which ships SYNC-213 (Fargate filing figures). `ddp-sync` recreated only.
2. **api-v3 on EC2 at core `034a1d5c235d195d55bf20c5b859da991339daf2`:** `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`, then recreate `api` only (the build imports the app first). Then the pin check with all three named, as in `341d60d`.

## NOT approved (each needs its own go note from Ramon's own words)
The Mac's ddp-sync, the Mac's paused/resumed policy run and the Mac's api-v3 (Ramon ran `refresh-api-v3.sh` himself at 15:08 UTC: it is already on `034a1d5c`); step 3 (the keys release for New York and DC, including the read grant); step 4 (the manifest rollout); any scrape, rescrape (including Louisiana), archive, relabel, recompute, trigger or load; `replica_routing`; `legbot_replica`; any write to the broker; any rollback; any change to a security group, ACL or route (Ramon applied the Texas FTP rules himself).

## Gates, yours to check first (as `341d60d`, `db0ef2b`, `7514b39`)
No cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; the Massachusetts scrape (`ma-2fa08de42ce6`) and Florida 2024 (`fl-3df615ca1358`) were running on revision 108 at 15:09 UTC: read their state and wait if still running; avoid Sunday from 02:00 UTC and each nightly start (Pennsylvania 04:00 UTC runs about 7 hours); save the log; tag the running image for rollback; recreate only the named service.
**One thing only you can see: your policy queue driver.** Per `4df5748` your driver (and the stop file set at 15:50 UTC on Ramon's word, "pause the queue after Chunk 05") lives in the ddp-sync container on this host and is polling the Mac's chunk 05 run (started 15:44 UTC, paused 16:09, resumed ~17:29, 124 of 658 at 17:47; expected end about 21:00 UTC). A recreate of that container ends the polling and may lose the stop file. You choose the moment: if you judge it safer, wait until chunk 05 has ended and you have read its result (about 21:00 to 22:00 UTC), and say so in your reply; otherwise rebuild now, and after the recreate make sure the driver cannot start chunk 09 (stop file or driver gone) and say what you did. The Mac's run itself does not depend on your container.

## Rollback (yours to report, not to run unless Ramon says so)
As in `7514b39`: the previous ddp-sync image tag you saved, and the previous api-v3 image. Report before and after.

## Please reply with
What was running before, the moment you rebuilt, the commands and their results, the pin check output (expected to pass after both), any warning (SYNC-213's "no usable filing figures" line should be gone on the next Fargate load), what you did about the driver and the stop file, and anything that still needs Ramon himself.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
