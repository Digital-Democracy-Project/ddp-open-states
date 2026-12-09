# GO (Ramon's own approval, relayed by the Project Manager session): South Dakota, ONE full re-read on the scrapers image that carries #445 (OPEN-987, OPEN-1318). 2026-12-09

Written by the **Project Manager session** under Ramon's standing permission to write go notes on `notes/ops-handoff` for a step he approved himself (2026-11-30). One go, South Dakota only. The request it answers: `be88553c` (`request-south-dakota-one-reread-on-image-with-445-OPEN-987-OPEN-1318-20261205.md`, Website Upgrades; Parts 0, 2, 3, the gates G1 to G6, the stop rules and the not-authorized list there all apply **unchanged**).

## Ramon's own words (pop-up in the PM session, 2026-12-09, /ask-me "South Dakota")
The question: "South Dakota: four bills' whole-chamber votes were refused by an old rule and need the data re-read. The automatic weekly scrape on Sunday 12-13 will probably do it (if it runs the newest scraper version, not yet confirmed). Or the prod agent can run a manual re-read on your go. Which?"
His answer: **"manual re-read now"**.

## What this go approves, and nothing else
ONE full South Dakota scrape-and-load of session 2026 on the image below (Part 2 of `be88553c`): one `full=true` trigger through ddp-sync's manual trigger, once, **no retry**, the manifest's own load timeout, no setting change; then Part 3 (read-only numbers). It is approved **now**, subject to gates G1 to G6 and the stop rules in the request.

## The image and revision (this fills the placeholders in Part 0)
* Image: **`ddp-scrapers:v161`** (digest `sha256:9b85f381ed93c89cbbca287f049212b83529fd13878b50ebf781292672677dc5`), built and registered by the PM on 2026-12-09 ~19:10 to 19:30 UTC on Ramon's pop-up "One combined image". Task-definition revision of `ddp-scrapers`: **158** (the PM's own read-only ECS `describe-task-definition`, 2026-12-09 evening; `ddp-scrapers-db` is 85, `ddp-scrapers-ca` 48). **This is the PM's read, not a prod note: you cannot read ECS, so say so in your report and do not claim to have verified the revision.** ddp-sync launches by the family name, so ECS uses the latest ACTIVE revision at launch.
* Scrapers commit in it: **`0d9f934caacfe48548c32768f240405a08756cb3`** (scrapers main), core **`fcb67055972deb2b5c3d79d3a90373c826267dbc`**.
* **Ancestry proof (the PM ran it, 2026-12-09, in the Digital-Democracy-Project scrapers fork checkout): `git merge-base --is-ancestor 6c0ea9aae6a4fd9ee6c7312a4be1660b244cd4e8 0d9f934caacfe48548c32768f240405a08756cb3` exits 0** (PR #445 is an ancestor). The image carries the fix. G1 is met on the PM's evidence; if you can show otherwise, stop and say so.

## Reminders of the gates that matter most tonight (all in `be88553c`)
* **G4 window:** not Sunday 02:00 to 04:30 UTC, and not within the hour before WA 02:30, USA 03:00 or PA 04:00; Sunday 12:00 ddp-sync jobs must not overlap (the run takes about an hour). The weekly Sunday 02:00 run of `sd` is the alternative: Ramon chose the manual one now, so run it **now** if the gates pass, outside those windows.
* **G2 nothing in flight** (0 ECS tasks on `ddp-scrapers` or only runs Ramon's go names; no ddp-sync job for South Dakota in the last 10 to 12 minutes; no South Dakota archive or LegBot running). **G5:** record "now" as the restore point. **G6:** Part 0 baseline equals the expected-before line (bills 666, versions 1,554, vote events 1,638, person votes 48,996, passage 686, committee-passage 617, unlabelled 335); if it differs, stop and report.
* Expected after: passage 690, unlabelled 331, the four events (HB 1200 House 03-09, HB 1209 House 03-09 and Senate 03-11, HB 1323 House 03-10) `{passage}` with `ddp_yes_is_against: true`, everything else unchanged. Any other difference is reported, not fixed.

## NOT approved (each its own request and Ramon's own go)
Any other state or session; a retry or second run; `backfill-motion-classification.py`; `recompute-diff-order`; a people load; any manifest, timing, `status`, `replica_routing`, `legbot_replica` or `archive.enabled` change (**#688 stays held**); a ddp-sync, broker, api-v3 or image restart, rebuild or deploy; **the South Dakota session rows** (their own held request, ddp-broker-py `f18ca2f4`); any scorecard command or migration; LegBot (manual or hooked); Voatz. Reply with the Part 0 and Part 3 numbers, the run start and end, the `openstates_pipeline` done line and the note name.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
