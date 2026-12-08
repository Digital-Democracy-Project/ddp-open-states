# REQUEST (NOT A GO): Wisconsin first scrape, ONE run, once. Step 3 of 3 for Wisconsin. OPEN-1025 (epic OPEN-146). 2026-12-08, Onboard New States (ONS) helper

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming Wisconsin and this scrape. Ramon's 12-08 decision (PM relay): "Yes, prepare the requests (Recommended)". That prepares the notes; it is not a go for any step. Part 0 is read-only and needs no go.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming Wisconsin, this scrape and the steps before it done:** one `POST`, no retry, then the reports in Part 3.
3. **Part 2:** while it runs, post one short status note at the hour marks listed there; at the end the report in Part 3. Then stop and wait for `reply-verified-wi-first-scrape`.

## Order (three Wisconsin notes; each complete on its own)
1. `request-wi-people-load-OPEN-1025-NOT-A-GO-20261208` (people). 2. `request-wi-manifest-advance-and-cloud-lists-OPEN-1025-NOT-A-GO-20261208` (manifest `scraping`; PR ticket OPEN-1401). 3. **This note.** **This scrape holds until both earlier steps are DONE and read back**: ddp-sync answers 409 for a state with no legislators in production, and a `probing` state is not a scrape target.

## Why (plain words)
Wisconsin has never been stored in production: no bills, votes or documents on the replica, no Wisconsin bill or vote anywhere. Every later checklist step (Stage 3 gates, the govbot check, bill stages, the motion rules OPEN-1253, the scorecard rules BROKER-694, the text checks, a sample LegBot run) needs stored Wisconsin data. The only probe sample is 100 bills of 2025 plus the special session's 2 bills.

## The code (name it in the report)
* **Image:** the **newest ACTIVE** `ddp-scrapers` revision at the go. On 12-08 that is **v156 = revision 153** (db 80, ca 43, core `1db97f92ab8ea48d35dce6702f41f52e34336c5d`; the PM note `update-sc-rescrape-newest-active-image-v156-revision-153-OPEN-976-20261208`), **not v153 (revision 150)**: v153 lacks scrapers **#484** (Wisconsin vote pages requested at their final URL, OPEN-1391; merge `bc3658204737bff04448edc4e405180cac8d1ff5`), and the v153 probe got its first 429 on the first vote page. v155 (revision 152) and v156 (revision 153) carry #484 (the v156 probe: three vote pages 200 on Fargate, 10.0 s apart, hops 0).
* **Gate A:** name the active revision and its scrapers commit and prove `git merge-base --is-ancestor bc3658204737bff04448edc4e405180cac8d1ff5 <scrapers sha>`; if it is not an ancestor, **stop** (the first vote page would draw a 429 again). Say if a newer revision than 153 is active and what it adds (I do not need Wisconsin motion rules in it: OPEN-1253 is not built; see "What the data will look like").

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/wi?sessions=2026S1,2025`
* One call, no `full=true` (Wisconsin has no watermark and its scraper takes no `start=`, `scrape.start_filter: false`, so every run walks the whole session; `full=true` adds only a long lock), **no `skip_people_check`**, no other argument, **no retry**.
* `sessions=` names the two sessions the scrapers list marks `active: True`: **`2026S1`** ("May 2026 Special Session", `identifier` `2026S1`, 2 bills: SB 1 and AB 1; the entry in the scrapers' list) **first**, then **`2025`** ("2025-2026 Regular Session", `identifier` `2025`). They run in turn; **one archive after the last**. 2026S1 first on purpose: it takes about 35 s (the v156 probe: 2 bills in 34.3 s), so the pipeline's first real answer arrives at once, before the long session. The same two sessions are what a plain run reads (every `active: True` session); naming them only stops a later flip (for example the inactive `2027` entry, OPEN-1377) from changing what this run reads.
* **Session codes vs the broker's regex:** the code is `2026S1`; the probe's gate G (12-08, Mac half) warned that **`2026S1` does not match the broker's session-code pattern**. That affects the **broker's session rows later**, not the scrape and not the load. Nothing in this request touches session rows.
* **The alternative if Ramon prefers a smaller first bite (his choice; not what I recommend, see the arithmetic):** `POST /ddp-sync/v1/trigger/openstates-scrape/wi?sessions=2026S1,2025%20chamber=upper` (the Senate side of 2025: 1,185 SB + 149 SJR + 7 SR = 1,341 bills; `chamber=` is the scraper's own argument, the form `timing.usa.sessions` already uses). It would need a second trigger later for `chamber=lower` under its own go. The go says which trigger.

## Gates (Part 0 proves each; stop if any fails)
1. **People loaded** (`request-wi-people-load...` done and read back; ddp-sync would answer 409 otherwise: a 409 means stop and report).
2. **Manifest rolled out** (`wi` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host file; `request-wi-manifest-advance...` done and read back). A `404` "Unknown target" answer means it is not: stop.
3. **No Wisconsin run in flight** (a 409 from the trigger = a run or archive holds the lock = stop and report; never `skip_people_check` to get around it).
4. **Outside the windows (UTC):** not Sunday from 02:00 (next: 2026-12-13 02:00) or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or of a weekly slot (12:00 UTC days: ma, va, ut, ar and the others in `timing`). Wisconsin has **no `timing` entry**, so the scheduler will not start a Wisconsin run of its own (SYNC-223); this is the only Wisconsin run. A suggested slot: start between 13:00 and 16:00 UTC on a weekday, so a 6 to 9 hour run ends before the next night's windows. Other states' runs in flight (12-08: `ma`, `sc`, `mn`, `mt`) do not block it: different sites, per-state locks.
5. **Image proven** (Gate A above), and Wisconsin's **LegBot setting is off** (`legbot_replica: false`; no LegBot hand-off is expected or authorized).
6. **Restore point recorded:** RDS latest restorable time if you can read it, else "now" UTC. (Loads are upserts keyed on the source ids; there is no data rollback.)

## Expected duration (the arithmetic; show it in the report next to the real number)
**Size of the 2025-2026 session** (I could not read our own index: no Wisconsin is stored and a live read from the Mac is not allowed; the counts are from the public upstream OpenStates scrape of the same legislature, the `govbot-data/wi-legislation` repository, last pushed 2026-11-25, session `2025`): **2,749 bills = 1,238 AB + 1,185 SB + 153 AJR + 149 SJR + 17 AR + 7 SR**; **2,293 vote events**; **417 distinct vote pages** (`/document/votes/2025/avNNNN|svNNNN`: 150 referenced by Senate-origin bills, 267 by Assembly-origin bills). Session `2026S1`: 2 bills. These are close to final (the floor periods are over), not measured on our scraper.
* **A. Ramon's rule (6 s a bill, vote pages 10 s apart):** 2,749 x 6 s = 16,494 s (4.58 h); 417 x 10 s = 4,170 s (1.16 h); **total 20,664 s = 5.7 h.**
* **B. The probe's own pace:** the v156 probe's second pass (100 bills of 2025, Senate bills 1 to 100, 31 vote pages) took 539.8 s total minus the 34.3 s special-session pass = about 505 s = 5.05 s a bill; x 2,749 = 13,880 s = **3.9 h**. This sample is vote-heavy (31 vote pages in 100 bills against 417 in 2,749), so B is low.
* **C. A request model, upper end** (the code, `scrapers/wi/bills.py`: 1 history page per bill plus up to 2 more for "Amendments" and "Record of Committee Proceedings" (the fiscal-estimate pages are no longer fetched), 2 s a request at the state's 30 a minute, a 60 s pause after every 50 requests, vote pages 10 s apart): 2,749 x 3 = 8,247 bill requests + 417 vote pages + about 10 index pages = about 8,700 requests; x 2 s = 17,400 s; 8,700 / 50 = 174 pauses x 60 s = 10,440 s; **27,840 s = 7.7 h**; add the 417 vote gaps with no overlap (4,170 s) for the worst case: **32,010 s = 8.9 h**. At 2 requests a bill: 5,925 requests, 11,850 s + 118 x 60 = 7,080 s = 18,930 s = 5.3 h (6.4 h worst case).
* **Result: every estimate (3.9 to 8.9 h, centre 5.7 to 7.7 h) is under the 12 h limit** (`cloud_path.fargate.max_wait_seconds` 43200 s; since OPEN-477 it is **one "still running" alert, not a stop**; ddp-sync stops a run only after **45 minutes with no new task-log line**, `stall_seconds` 2700). The manifest's `scrape.timeout_s` 21600 (6 h) is the Mac wrapper's ceiling (`scrape_timeout_s`, read from the Mac path of `openstates_scrape.py`); **I did not verify whether the Fargate path reads it**: if it did, estimates above 6 h would be cut off, so **please say in Part 0e what ddp-sync log line gives the run's ceiling** when you launch (do not change anything). After the scrape: the load into RDS (unmeasured) and the whole-state archive of about 2,750 bills (unmeasured; `archive.timeout_s` 14400 = 4 h is the manifest's value; the pipeline's own archive retries two times then alerts).
* **Why one whole run and not a smaller bite:** it fits. **The honest risk is not the clock but the site:** the first 429 came after about 264 requests in 4 min 10 s (12-01), and the pause and the 10 s gap (OPEN-1111, OPEN-1191) were built on estimates; the probe never made more than about 150 requests. A run of about 8,700 requests is the first real test of them. If a 429 ends it, **the run fails** (a refused vote page is never stored as a roll call without voters: OPEN-1189) and we learn the limit at the cost of hours, not of data. That is why the Senate-only trigger above is offered; the choice is Ramon's.

## Part 0. Read-only reads (now; paste the lines)
0a. The active `ddp-scrapers` revision, its scrapers commit and its core commit, and the Gate A proof (expected: revision 153 or newer, core `1db97f92` or newer).
0b. In flight now: ddp-sync locks and Fargate tasks (12-08 14:31 UTC: `ma`, `sc`, `mn`, `mt`), the next scheduled starts.
0c. Wisconsin in production, baselines (expected all zero; Mac replica 12-08: all zero):
```sql
SELECT s.identifier, count(b.id) AS bills FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:wi/government' GROUP BY s.identifier ORDER BY 1;
SELECT count(*) AS vote_events FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:wi/government';
SELECT count(*) AS wi_docs FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:wi/government';
```
0d. The ddp-sync log line that states a Wisconsin run's ceiling (see above), and that `wi` is a known trigger target once the manifest is rolled out (read-only: do not trigger).
0e. Confirmation that no ddp-sync restart is planned within the 12 hours after the intended start (a restart marks the in-flight run orphaned and resumes it; I want to know of one).

## Part 1. The scrape (only under a go naming Wisconsin and this scrape)
Gates above, all met; restore point recorded. One call, `POST /ddp-sync/v1/trigger/openstates-scrape/wi?sessions=2026S1,2025` (or the alternative the go names). **Paste the HTTP answer, the run id and the start time.** A 409 or 404 means stop and report. **No retry, ever, from this note.**

## Part 2. Stop rules while it runs (stop = do not trigger anything, post a note, wait for me and Ramon)
1. **Stop and report** on any **429, 403 or challenge page** in the task log or ddp-sync log (quote the first such line, the request number if the log shows it, and the time since start), on **any error** or traceback, or when ddp-sync marks the run failed or stalled.
2. **At 10 h since the trigger**, post a status note (last log line, bills stored so far if you can read it, the rate) and do not start anything else. **Stopping the task is not yours or mine to decide**: a stalled run is stopped by ddp-sync itself after 45 minutes without a log line; a slow one that still logs is left running unless Ramon's own go says stop.
3. **Unexpected counts:** stop and report if the loaded counts after the run are outside these bands (they follow from the upstream counts above): `2025` bills below 2,300 or above 3,200; vote events below 1,900 or above 2,800; **0 roll calls with named voters**; or any bill the load rejects.
4. **Do not** re-trigger the same state, run the Senate alternative after a failure, rerun the archive by hand, or trigger anything else on a failure. The pipeline's own **archive retries** (two, then an alert) are not mine to stop; report what they do.
5. Status notes only at **2 h, 6 h and 10 h** after the start (short; no new `request-` needed).

## Part 3. What you report (one `report-wi-first-scrape-OPEN-1025-<date>.md` at the end)
Run id; the image revision and scrapers/core commits; start and end time and **duration** (scrape, load, archive separately); **counts per session** (bills, vote events, documents/versions stored, files, errors) and the **failed** count; whether the **unmatched-voter / people check** printed anything (names and counts); the **archive result** (documents archived, text extracted, duration, retries); any alert posted; the restore point; and Part 0c's three queries again (the production totals after).

## What the data will look like (so nobody is surprised)
* **Vote labels come from the scraper as it is today.** There is **no `wi` block in `motion_classification.yaml`** (OPEN-1253, To Do; gate E WARN). The v156 sample read 170 vote events: **97 stored passage, 24 amendment, 49 none**; 34 named roll calls (21 Senate, 10 Assembly in 2025, 3 in 2026S1) and 136 committee and amendment tallies without names; two unlabelled floor-type votes (AB 1 CONCURRENCE failed 15-18; SB 45 PASSAGE 19-14). So after this scrape the stored labels will be wrong for some votes, and OPEN-1253 plus a **whole-session rescrape on a later image (about the same length again)** are expected. **That is the reason to run this scrape: it gives the full set of motion texts to write OPEN-1253 and BROKER-694 from.** If Ramon would rather wait for OPEN-1253, the go note says so; I do not ask for the wait.
* Sponsors and voters resolve against the people load; the Mac half of the probe read 0 of 229 roll-call voter rows unresolved. The people files stop at 2027-01-03 (no 2027 turnover yet).

## Rollback
**None for the data** (an upsert into RDS; the load is idempotent but not reversible by a statement I could write safely), by design for a first scrape. The restore point recorded in Part 1 is the reference. If the stored data turns out wrong, a Wisconsin-only clean-up or a rescrape is a new request with its own go.

## Not authorized
Any other state; `skip_people_check`; `full=true`; any session other than `2026S1` and `2025` (and the 2027 entry); a retry or a second trigger; any LegBot run or `legbot_replica` change; any session-row change in the broker; Voatz; a broker release; any recompute (`recompute-diff-order`) or relabel; `replica_routing`; a `timing.wi` entry or any ddp-sync config change, deploy or restart; an image build or registration; a manifest change; a people load or refresh; stopping or killing the task by hand.

## What I check on the Mac side after your report (all read-only)
* **Stage 3:** `quality_check.py --structural wi` on the replica once it has caught up (limits: unresolved attribution 4.7%, versions with no stage 5.5%), then the Stage 5 **govbot** check `quality_check.py --coverage wi 2025` (the public `govbot-data/wi-legislation` is the comparison; expect its 2,749 bills and 2,293 vote events as the yardstick).
* **Bill stages:** `validate_bill_stages --jurisdictions wi` (action order stored oldest first, no impossible stage sequence, passed-one-chamber near the recorded passage votes).
* **Votes and motions:** distinct motion texts with their stored classification and pass rate, roll calls with names against committee/amendment tallies, counts per chamber: the measurement for **OPEN-1253** (motion block) and **BROKER-694** (scorecard rules). Text checks over every comparison, version order, the not-a-version papers, outlines, the readiness check request and the sample LegBot run in dev follow in their own steps.
* The `2026S1` session code against the broker's pattern, for the session-rows request later.

Tickets: OPEN-1025 (go-live), OPEN-1111 (12 h limit, 429), OPEN-1191 (vote pages 10 s apart), OPEN-1391 (#484), OPEN-1253, BROKER-694, OPEN-1377, OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
