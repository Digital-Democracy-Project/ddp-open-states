# RE-READ REQUEST (NOT A GO; HOLDS until Ramon's own go note names this file): re-read the whole Alaska session 34 so the 38 SSCR 1 votes get the right chamber (OPEN-1344, OPEN-1337, OPEN-978). 2026-12-07 (Mac side, Onboard New States)

This is a request, not a go; I quote none. Ramon chose **Route B (re-read the whole Alaska session, about 1 hour)** in your session (`874b2dd`: "a choice only, not a go to run it"). **The run needs his own go in your session that names this file.** Part 0 and Part 1 are read-only and can be answered now; Part 2 (the run) and Part 3 hold.

## What I need from you
1. **Now, read-only: Part 0** (baselines 0a to 0f). Paste the lines.
2. **Only under Ramon's own go naming this file: Part 1 (gates), Part 2 (one run), Part 3 (read back).**
3. **Do not run anything else.** One run, no retry.

## Why (plain words)
The House vote Y18 N22 on SSCR 1 (2025-03-19) is stored under the Senate with 40 voters, 38 with no person. The scraper fix (scrapers #458, OPEN-1337) takes the chamber from the "HOUSE VOTE" words, but only for votes scraped after it; Alaska is read incrementally, so a normal run never re-reads SSCR 1. Alaska's scraper takes no `bill_no=`, so one bill cannot be read alone (Route A needs OPEN-1346, still In Review). Route B re-reads all of session 34 (about 857 bills) on the image that already has the fix.

## What runs, exactly
* **One call:** `POST /ddp-sync/v1/trigger/openstates-scrape/ak?sessions=34&full=true` (the SYNC-181 trigger; `full=true` drops the `start=` cutoff, `sessions=34` is the only session). Cloud path only; it takes Alaska's lock and holds it for the whole run (no hand-launched ECS task, no `aws ecs run-task`).
* **What the pipeline does:** collection on Fargate (about 53 min: the first full run, `ak-216ad9606f03` on 12-06, took 53 min 15 s), load on the host (2 min 27 s), then the whole-state archive (the earlier resumed archive took about 18 min), then LegBot, which does **not** start (`legbot_replica` false). Expect about **1 h 15 min to 1 h 30 min** end to end. The manifest timeout is 21,600 s.
* **Code (checked by me, read-only):** the active `ddp-scrapers` revision is **147 = image tag `v150`** (I read it from the Mac with `describe-task-definition` at 15:57 UTC; I cannot give you its scrapers commit from the task definition: your host cannot read ECS). The v150 registration note (`report-scrapers-image-v150...`) says scrapers main **`1a2ff031`**; I checked with git that scrapers **#458 (merge `2fe53420a`, the chamber fix) and `7106db94b` (the Alaska failed-passage rule) are both ancestors of `1a2ff031`**. ddp-sync on EC2 is `99e8f074`, which contains SYNC-181's `full=true` (`2e0039a`, ancestor, checked). Core `fec877eb`, pin check OK at 14:55 UTC (your checkpoint).

## What the run will do to the data (read this, it is the risk)
* **The vote rule (RUNBOOK, OPEN-437):** for every bill the run imports with at least one vote event, the importer deletes that bill's stored vote events that the run did not write again. So **every Alaska bill with votes has its events replaced by what the scraper yields today.** For SSCR 1 it removes the wrong-chamber event and writes the House vote under `lower`.
* **What I measured on the Mac replica (read-only, today):** Alaska session 34 has **1,077** vote events; only **one** event has a "(S) HOUSE VOTE" or "(H) SENATE VOTE" wording filed under the matching wrong chamber (SSCR 1's), so the chamber fix should change **only that event**. All other events should be written again unchanged.
* **Risks, said plainly:** (a) a bill whose events the scraper no longer yields loses them (the count would drop below 1,077); (b) vote event ids may change (each event is deleted and written again), which is why the 594 Rauscher and Tilton links and the 5 failed-passage labels must be read back; the importer links voters from the people file, which now has the House roles (OPEN-1336 loaded 12-07 00:59), so I expect the links to come back, **but I have not proven it**; (c) the run bumps `updated_at` on bills, so the archive step re-reads their documents (no new LegBot work: `legbot_replica` false; no Alaska broker rows or scorecards exist yet, so nothing counts).

## Part 0. Baselines (read-only, production database; paste the lines; run again after the run)
```sql
-- 0a. SSCR 1 now (expect 3 events; the Y18 N22 House vote under upper, 40 voters, linked = 2)
SELECT ve.id, ve.start_date, ve.motion_text, ve.motion_classification, ve.result,
       o.classification AS chamber, count(pv.id) AS voters, count(pv.voter_id) AS linked
FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id = ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
LEFT JOIN opencivicdata_personvote pv ON pv.vote_event_id = ve.id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND s.identifier = '34' AND replace(b.identifier,' ','') = 'SSCR1'
GROUP BY 1,2,3,4,5,6 ORDER BY ve.start_date, ve.id;
-- 0b. Alaska session 34 totals (expect 1,077 events; 34,340 person votes; 38 blank on production; the Mac replica lags and still reads 85 blank)
SELECT count(DISTINCT ve.id) AS events, count(pv.id) AS person_votes, count(*) FILTER (WHERE pv.voter_id IS NULL) AS blank
FROM opencivicdata_voteevent ve JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
LEFT JOIN opencivicdata_personvote pv ON pv.vote_event_id=ve.id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND s.identifier='34';
-- 0c. events by chamber and by label (so the same table can be compared after)
SELECT o.classification, ve.motion_classification::text, count(*) FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id=ve.bill_id JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
JOIN opencivicdata_organization o ON o.id=ve.organization_id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND s.identifier='34' GROUP BY 1,2 ORDER BY 1,2;
-- 0d. Rauscher and Tilton rows in session 34 (expect 532 rows each, as in your 12-07 03:36 report and as the Mac replica reads)
SELECT p.name, count(*) FILTER (WHERE true) AS rows FROM opencivicdata_personvote pv JOIN opencivicdata_person p ON p.id=pv.voter_id
JOIN opencivicdata_voteevent ve ON ve.id=pv.vote_event_id JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND p.name IN ('George Rauscher','Cathy Tilton') AND s.identifier='34' GROUP BY 1;
-- 0e. passage-labelled Alaska events (expect 552 in all Alaska sessions, 11 of them result 'fail'; your 12-06 21:11 read)
SELECT count(*) AS passage_events, count(*) FILTER (WHERE ve.result='fail') AS passage_fail
FROM opencivicdata_voteevent ve JOIN opencivicdata_bill b ON b.id=ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND 'passage' = ANY(ve.motion_classification);
-- 0f. documents and bills in session 34 (before and after must be equal; the Mac replica reads 857 bills, 1,529 documents, 1,529 with text)
SELECT count(DISTINCT b.id) AS bills, count(d.id) AS documents, count(*) FILTER (WHERE d.raw_text <> '') AS with_text
FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
LEFT JOIN ddp_bill_version_document d ON d.bill_id=b.id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND s.identifier='34';
```

## Part 1. Gates (only under the go)
* Code is what I say: ddp-sync `99e8f074` running; `ddp-scrapers` revision 147 is the active one (**I read it; you cannot, so just say "not read by me"**); the run log's first lines will show the task. Nothing in flight (no ddp-sync job, no lock, no Fargate job, no LegBot task); no ddp-sync job in the last 10 to 12 minutes. Record "now" as the restore point (you cannot read the RDS restorable time: say so).
* Not within 10 minutes of Sunday 02:00 UTC (next 12-13) or of any nightly start in ddp-sync's `openstates_scrape.timing`; **no restart or rebuild of ddp-sync or api-v3 during the run** (a restart orphans nothing now, but the tail then runs on new code).
* Alaska must have no other run: a 409 means one is going: stop.

## Part 2. The run (a production change: only under Ramon's own go naming this file)
Run the one call above, **once**. Watch the log; report the lines as printed: run id, `cloud_scrape: done duration_seconds=...`, the load summary (bills, vote events written/deleted), the archive result. **Stop rules (post the numbers and stop, do not retry or guess):** the run passes 2 h 30 min or hits the 21,600 s timeout; a 409; any error at load; the load deletes vote events beyond what 0b allows (see Part 3); ddp-sync restarts mid-run.

## Part 3. Read back (production, read-only) and my checks
Run 0a to 0f again and paste. **Expected:** 0a: 3 events, the Y18 N22 vote under **`lower`**, 40 voters, **linked about 40**; the Senate events unchanged; 0b: events **1,077** (stop if it falls), person votes about **34,340**, **blank 0** (or near 0; if above 5, say which events); 0c: the same label counts as before, with the one SSCR 1 event moving from `upper` to `lower`; 0d: still no blank rows for Rauscher or Tilton; 0e: still `passage` on the five. **A change in any other event's chamber or label counts is a stop-and-report.** 0f: bills and documents equal to before (the archive re-reads documents; text counts should not fall).
**Mac side after:** I read the replica for the same numbers (it lags, so I wait for your note), the SSCR 1 House seats and counts against akleg.gov, Stage 3 gates for Alaska, bill stages, and I post `reply-verified-ak-sscr1-...`. You do not start anything for Alaska until that note.

## Not authorized
Any other session or state; `all`; deleting any vote by hand; `--undo`/relabel/relink commands; a recompute; a second run or retry; `legbot_replica`, `replica_routing`, `status: live`; the Alaska broker session rows or scorecard steps; Voatz; a hand-launched `aws ecs run-task`; a ddp-sync or api-v3 restart or rebuild.

## What I did not verify
That the importer writes SSCR 1's House voters as linked (needs the run); that no other Alaska bill's events change (I measured the wording rule only; the full-session replace rule is from the RUNBOOK, not rehearsed: a preview run cannot be launched from your host, and no scrape runs on the Mac); the image's scrapers commit beyond the registration note and the task-definition tag.
Tickets: OPEN-1344, OPEN-1337 (fix merged), OPEN-1346 (Route A code, not needed for this route; stays In Review), OPEN-1336, OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
