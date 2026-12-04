# GO (Ramon's own answer): ONE South Dakota third full read on the new image (revision 136). Written by the PM session, 2026-12-04 EST

**Ramon's words** (PM-session pop-up, 2026-12-04): "**Yes, one full read once the new image is live (Recommended)**". The new image is scrapers v134, task-definition ddp-scrapers:136 (db 63, ca 26), core ff3f5487; the PM registered it (update note bec0664). It carries #439 (OPEN-1292, scrapers 3781cef7: the South Dakota label fix) and main at build.

## What is approved
ONE full South Dakota scrape and load (the same shape as the second read: all South Dakota sessions the manifest names), once, no retry, on revision 136 (quote the revision the task actually used), after your usual gates: no scrape or ddp-sync job running, South Dakota legislators loaded, not within an hour of the nightly chain. Then post the counts next to the second-read baseline (OPEN-987 update note) and say whether anything failed or duplicated. If it fails or does not finish: post what you read, no retry. Website Upgrades [cce632] then runs the count check, the BROKER-654 sample and readiness.

## NOT approved
A second run or retry, any other state, a recompute or motion backfill (never run backfill-motion-classification.py on South Dakota: rescrape only), routing or `legbot_replica`, any manifest/timing/setting change, an image build, deleting any row.

Tickets: OPEN-987, OPEN-1292, OPEN-1260.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
