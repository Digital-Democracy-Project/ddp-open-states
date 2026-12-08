# REQUEST (NOT A GO): Indiana first scrape, ONE run, once. Step 3 of 3 for Indiana. OPEN-1085 (epic OPEN-146). 2026-12-08, Onboard New States

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming Indiana and this scrape. Part 0 is read-only and needs no go.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming Indiana and this scrape, and only after the two earlier steps are DONE and read back:** one `POST`, no retry, then the reports in Part 3.
3. **Part 2:** while it runs, post short status notes at the hour marks listed there; at the end the report in Part 3. Then stop and wait for `reply-verified-in-first-scrape`.

## Order (three Indiana notes; each complete on its own)
1. `request-in-people-load-OPEN-1085-NOT-A-GO-20261208`. 2. `request-in-manifest-advance-and-cloud-lists-OPEN-1085-NOT-A-GO-20261208` (blocked on Ramon-only values and a manifest PR). 3. **This note.** **It holds until both earlier steps are DONE and read back:** ddp-sync answers 409 for a state with no legislators in production, and a `probing` state answers 404 (not a scrape target).

## Why (plain words)
Indiana has never been stored in production: no bills, votes or documents anywhere. Every later checklist step (Stage 3 gates, govbot check, bill stages, scorecard rules BROKER-664, text checks, a sample LegBot run) needs stored Indiana data. **Unlike Wisconsin, Indiana's vote labels are right from the first scrape:** the image carries the Indiana motion rules (scrapers #495, merge `38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3`; only a `3rd Reading` roll call is labelled passage; amendment ("2nd Reading"), committee-report and postponement votes and bare concurrence texts are not; Ramon 12-08: a concurrence vote does NOT count as passage).

## The code (name it in the report)
* **Image:** the **newest ACTIVE** `ddp-scrapers` revision at the go. On 12-08 that is **v158 = revision 155** (per the PM; I cannot read ECS). **Gate A:** name the active revision and its scrapers commit and prove `git merge-base --is-ancestor 38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3 <scrapers sha>`; if it is not an ancestor, **stop** (the votes would be stored all `passage` again, as on v111). **Your host cannot read ECS** (your 12-07 notes ffd771d, 266fce5): then the **PM session reports the active revision and the ancestry proof in its go note or a report note**, and you quote it. If neither exists, stop.
* ddp-sync and core pins: ddp-sync at or after the commit your 12-08 report names as deployed (`b15b758` or newer) with the Indiana manifest entry read (Part 0d); say the core commit the active image carries.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/in?sessions=2026`
* One call, no `full=true` (Indiana has no watermark and its scraper takes no `start=`, `scrape.start_filter: false`, so every run walks the whole session), **no `skip_people_check`**, no other argument, **no retry**.
* `sessions=2026`: the scrapers' list marks `2026` ("2026 Regular Session", the second regular session of the 124th General Assembly, 2026-01-09 to 2026-04-29) as the active session today. Naming it stops a later flip from changing what this run reads.
* **2027 start-date placeholder (OPEN-1141, scrapers #386):** the scrapers hold a PLACEHOLDER 2027 start `2027-01-04` (`SESSION_2027_START`; the legislature's own page gives only the latest reconvene day 2027-01-25, and the end 2027-04-29). From that date the list flips: `2027` becomes active, `2026` inactive, and the 125th session is not yet on the legislature's data service, so a plain run after that date reads a session with no data. **Run this scrape before 2027-01-04.** I did not read how `scrapable_from` offsets the date, and I did not verify that naming an inactive session works; do not rely on either. The real convening date is Ramon's open input.

## Gates (Part 0 proves each; stop if any fails)
1. **People loaded** (people note done and read back; a 409 means stop and report).
2. **Manifest rolled out** (`in` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host file; manifest note done and read back). A `404` "Unknown target" means it is not: stop.
3. **No Indiana run in flight** (a 409 from the trigger = a run or archive holds the lock = stop and report; never `skip_people_check`).
4. **Outside the windows (UTC):** not Sunday from 02:00 or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or of a weekly slot (12:00 UTC days). Indiana has **no `timing` entry**, so the scheduler will not start an Indiana run of its own (SYNC-223); this is the only Indiana run. Suggested: start between 13:00 and 16:00 UTC on a weekday. Other states' runs in flight do not block it (per-state locks, different sites).
5. **Image proven** (Gate A above), and Indiana's **LegBot setting is off** (`legbot_replica: false`; no LegBot hand-off expected or authorized).
6. **Restore point recorded:** RDS latest restorable time if you can read it, else "now" UTC. (Loads are upserts; there is no data rollback.)
7. **Nothing else for the shared Indiana API in flight** (no Indiana probe running at the same time; the PM session says so).

## Expected duration (the arithmetic; show it next to the real number)
I have **no count of the 2026 session's bills** (nothing stored, and no live read of any Indiana site is allowed from the Mac). The only measure is the v111 probe: **4.62 s a bill** (30 bills in 138.5 s, 77 vote events, 138 requests, no 401, 403 or 429). At that pace **1,000 bills take about 1.3 h and 1,500 bills about 1.9 h**; each bill's vote roll calls are PDFs fetched and read inside the bills scraper, so a vote-heavy bill is slower. This is my estimate, not a measured size: **the report's real bill count and duration are the data.** There is no hard time limit: the shared 12 h limit is **one "still running" alert, not a stop** (OPEN-477); ddp-sync stops a run only after **45 minutes with no new task-log line**. The manifest's `scrape.timeout_s` 21600 is the Mac wrapper's ceiling; whether the Fargate path reads it is not verified: please say in Part 0d what ddp-sync log line gives the run's ceiling (change nothing). After the scrape: the load into RDS (unmeasured) and the whole-state archive (unmeasured; `archive.timeout_s` 14400; two retries then an alert).

## Part 0. Read-only reads (now; paste the lines)
0a. The active `ddp-scrapers` revision, its scrapers commit and core commit, and the Gate A proof (or the PM's report of it, quoted, if your host cannot read it).
0b. In flight now: ddp-sync locks and Fargate tasks, and the next scheduled starts.
0c. Indiana in production, baselines (expected all zero; Mac replica 12-08: all zero):
```sql
SELECT s.identifier, count(b.id) AS bills FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government' GROUP BY s.identifier ORDER BY 1;
SELECT count(*) AS vote_events FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government';
SELECT count(*) AS in_docs FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government';
```
0d. The ddp-sync log line that states an Indiana run's ceiling, and that `in` is a known trigger target once the manifest is rolled out (read-only: do not trigger).
0e. Confirmation that no ddp-sync restart is planned within 12 hours after the intended start (a restart marks the in-flight run orphaned and resumes it).

## Part 1. The scrape (only under a go naming Indiana and this scrape)
Gates above, all met; restore point recorded. One call, `POST /ddp-sync/v1/trigger/openstates-scrape/in?sessions=2026`. **Paste the HTTP answer, the run id and the start time.** A 409 or 404 means stop and report. **No retry, ever, from this note.**

## Part 2. Stop rules while it runs (stop = trigger nothing, post a note, wait for me and Ramon)
1. **Stop and report** on any **401, 403, 429 or challenge page** in the task log or ddp-sync log (quote the first such line and the time since start), on **any error** or traceback, or when ddp-sync marks the run failed or stalled. A 401 or 403 on a bill-text PDF (the key) is a ticket, not a retry.
2. **At 6 h and 10 h since the trigger**, post a status note (last log line, bills stored so far if readable, the rate); start nothing else. Stopping the task is not yours or mine to decide: a stalled run is stopped by ddp-sync after 45 minutes with no log line; a slow one that still logs is left running unless Ramon's own go says stop. (Also a note at 2 h.)
3. **Unexpected counts:** stop and report if, after the run, there are **0 vote events**, **0 roll calls with named voters**, or any bill the load rejects. I give no bill-count band (I have no source for the size); report the number and I read it.
4. **Do not** re-trigger the state, rerun the archive by hand, or trigger anything else on a failure. The pipeline's own **archive retries** (two, then an alert) are not mine to stop; report what they do.

## Part 3. What you report (one `report-in-first-scrape-OPEN-1085-<date>.md` at the end)
Run id; the image revision and scrapers/core commits; start and end time and **duration** (scrape, load, archive separately); **counts for session 2026** (bills, vote events, documents/versions stored, files, errors) and the **failed** count; **the vote-label counts as stored** (`SELECT classification-of-motion, count(*)` over the Indiana vote events: how many `passage`, how many unlabelled; I expect `passage` only on `3rd Reading` texts); whether the unmatched-voter / people check printed anything (names and counts); the **archive result** (documents archived, text extracted, duration, retries, any 401 or 403); any alert posted; the restore point; Part 0c's three queries again.

## Rollback
**None for the data** (an upsert into RDS), by design for a first scrape. The restore point from Part 1 is the reference. If the stored data turns out wrong, an Indiana-only clean-up or a rescrape is a new request with its own go.

## Not authorized
Any other state; `skip_people_check`; `full=true`; any session other than `2026`; a retry or a second trigger; any LegBot run or `legbot_replica` change; any session-row change in the broker; Voatz; a broker release; any recompute or relabel; `replica_routing`; a `timing.in` entry or any ddp-sync config change, deploy or restart; an image build or registration; a manifest change; a people load or refresh; stopping or killing the task by hand.

## What I check on the Mac side after your report (all read-only)
* **Stage 3:** `quality_check.py --structural in` on the replica once it has caught up (limits: unresolved attribution 4.7%, versions with no stage 5.5%), then the Stage 5 **govbot** check `quality_check.py --coverage in 2026` (public `govbot-data/in-legislation` as the comparison).
* **Bill stages:** `validate_bill_stages --jurisdictions in` (action order oldest first, no impossible stage sequence, passed-one-chamber near the recorded passage votes).
* **Votes and motions:** distinct motion texts with stored label and pass rate against the #495 rule (3rd Reading only is passage; concurrence is not), roll calls with names, counts per chamber: the measurement for **BROKER-664** (scorecard rules). Text checks over every comparison (PDF text: struck-out and new-law markers), version order, not-a-version papers, outlines, the readiness-check request and the sample LegBot run in dev follow in their own steps.
* The Indiana session code `2026` against the broker's session-code pattern, for the later session-rows request.

Tickets: OPEN-1085 (go-live), OPEN-1087 (motion rules, #495), OPEN-1141 (2027 placeholder), BROKER-664, OPEN-477 (12 h alert), OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
