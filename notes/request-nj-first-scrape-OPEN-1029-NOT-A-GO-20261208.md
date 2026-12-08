# REQUEST (NOT A GO): New Jersey first scrape, ONE run, once. Step 3 of 3 for New Jersey. OPEN-1029 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming New Jersey and this scrape. Part 0 is read-only and needs no go. Ramon has given no go for any New Jersey production step.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming New Jersey and this scrape, and only after the two earlier steps are DONE and read back:** one `POST`, no retry, then the reports in Part 3.
3. **Part 2:** while it runs, short status notes at the hour marks listed there; at the end the report in Part 3. Then stop and wait for `reply-verified-nj-first-scrape`.

## Order (three New Jersey notes; each complete on its own)
1. `request-nj-people-load-OPEN-1029-NOT-A-GO-20261208` (commit 24b6e09: 361 files, trial then real load, each its own go). 2. The manifest advance (held draft PR #672, head 6be9c6d5: `probing` to `scraping`, `people_refresh`, `archive.enabled`, `cloud_path`; Ramon accepted its four inputs 12-08, relayed; it needs its own request and go, and a rollout takes all of main). 3. **This note.** **It holds until both earlier steps are DONE and read back:** ddp-sync answers 409 for a state with no legislators in production, and a `probing` state answers 404 (not a scrape target).

## Why (plain words)
New Jersey has never been stored in production: 0 sessions, 0 bills, 0 vote events (Mac replica 12-08). Every later checklist step (Stage 3 gates, the govbot check, bill stages, the text checks, the scorecard recheck, a sample LegBot run, session rows) needs stored New Jersey data. The only samples are two probes (v159: 77 bills, 323 stored vote events). **Vote labels are right from the first scrape:** the image carries New Jersey's motion rules (scrapers #406) and the passage fix (#476: only `3RDG FINAL PASSAGE` is stored as passage; concurrence and `ADOPT GR` are not).

## The code (name it in the report)
* **Image:** the **newest ACTIVE** `ddp-scrapers` revision at the go. On 12-08 that is **v159 = revision 156** (per the PM) **or newer**. **Your host cannot read ECS** (your 12-07 notes): the **PM session reports the active revision and the ancestry proof in its go note or a report note**, and you quote it; if neither exists, stop.
* **Gate A: the scrapers commit of that revision must contain these merges (prove each with `git merge-base --is-ancestor <sha> <scrapers sha>`; if any is not an ancestor, stop):**
  * `9c3703b5cf877cee000a2983fd23f33ade91729f` (#476, OPEN-1383: only 3RDG FINAL PASSAGE is passage). Without it concurrence votes would be stored as passage.
  * `7d0792cff78cd33aff719b9c979b3215ffbac304` (#406, OPEN-1175: New Jersey motion rules).
  * `bfc80296a28e62ff7bc4d8a092c66df5781fbb55` (#403, OPEN-1039: each bill's vote events yielded right before the bill).
  * `7aed3b15d9af78de60336de23a66cf598cbc0b05` (#394, OPEN-1157: session types).
* ddp-sync at or after the commit your 12-08 report names as deployed, with the New Jersey manifest entry read (Part 0d). Say the core commit the active image carries.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/nj?sessions=222`
* One call, no `full=true` (New Jersey has no watermark and its scraper takes no `start=`, `scrape.start_filter: false`, so every run walks the whole session), **no `skip_people_check`**, no other argument, **no retry**.
* `sessions=222`: the scrapers' list marks **222 ("2026-2027 Regular Session", from 2026-01-13)** as the one active session (probe gate A, 12-08: 16 sessions, 1 active). It is the whole two-year session in one run. Naming it stops a later list change from altering what this run reads. (The manifest's `session_arg` is null on purpose, OPEN-24: that is the manifest value, not the trigger argument; if ddp-sync's trigger rejects `sessions=222` for New Jersey, **stop and report**: do not send a plain call to get around it.)

## Gates (Part 0 proves each; stop if any fails)
1. **People loaded** (people note done and read back; a 409 means stop and report).
2. **Manifest rolled out** (`nj` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host file; manifest note done and read back). A `404` "Unknown target" means it is not: stop.
3. **No New Jersey run in flight** (a 409 = a run or archive holds the lock = stop and report; never `skip_people_check`).
4. **Outside the windows (UTC):** not Sunday from 02:00 or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or of a weekly slot (12:00 UTC days). New Jersey has **no `timing` entry** (SYNC-223), so the scheduler will not start a run of its own; this is the only New Jersey run. Suggested: 13:00 to 16:00 UTC on a weekday.
5. **Image proven** (Gate A), and **New Jersey's LegBot setting is off** (`legbot_replica: false`; no LegBot hand-off is expected or authorized; see the 2027-only rule below).
6. **Restore point recorded:** RDS latest restorable time if you can read it, else "now" UTC. (Loads are upserts; there is no data rollback.)
7. **The archive key:** I expect none needed (`api_keys: []` in the manifest, probe gate B "no credentials needed"). **Not verified for the archive task**; say in Part 0 if the archive task's setup for `nj` names a key.

## Expected duration (honest: unmeasured)
I have **no count of session 222's bills** (nothing stored; no live read of any New Jersey site is allowed). The only measure is the probe's dry scrape: **77 bills in 7.6 s** on Fargate, because the scraper reads New Jersey's own bulk database and vote zip files (no page per bill), so the scrape itself should be minutes, not hours. The load into RDS and the whole-session archive (bill text documents as PDF and HTML) are **unmeasured** and are the long parts; the archive's `timeout_s` is 14400 (4 h) and the pipeline retries it twice, then alerts. The shared 12 h limit is **one "still running" alert, not a stop** (OPEN-477); ddp-sync stops a run only after **45 minutes with no new task-log line**. Please say in Part 0d which ddp-sync log line gives the run's ceiling (the manifest's `scrape.timeout_s` 21600 is not a measured value; I did not verify whether the Fargate path reads it). **The real counts and durations in your report are the data.**

## Part 0. Read-only reads (now; paste the lines)
0a. The active `ddp-scrapers` revision, its scrapers commit and core commit, and the Gate A proofs (or the PM's report of them, quoted).
0b. In flight now: ddp-sync locks and Fargate tasks, and the next scheduled starts.
0c. New Jersey in production, baselines (expected all zero; Mac replica 12-08: all zero):
```sql
SELECT s.identifier, count(b.id) AS bills FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nj/government' GROUP BY s.identifier ORDER BY 1;
SELECT count(*) AS vote_events FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nj/government';
SELECT count(*) AS nj_docs FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nj/government';
```
0d. The ddp-sync log line that states a New Jersey run's ceiling, and that `nj` is a known trigger target once the manifest is rolled out (read-only: do not trigger).
0e. Confirmation that no ddp-sync restart is planned within 12 hours after the intended start (a restart marks the in-flight run orphaned and resumes it).

## Part 1. The scrape (only under a go naming New Jersey and this scrape)
Gates above, all met; restore point recorded. One call, `POST /ddp-sync/v1/trigger/openstates-scrape/nj?sessions=222`. **Paste the HTTP answer, the run id and the start time.** A 409 or 404 means stop and report. **No retry, ever, from this note.**

## Part 2. Stop rules while it runs (stop = trigger nothing, post a note, wait for me and Ramon)
1. **Stop and report** on any **403, 429 or challenge page**, on **any error** or traceback, or when ddp-sync marks the run failed or stalled (quote the first such line and the time since start).
2. **Not failures (do not stop for these):** `unknown action: WITHDRAWN APP` warnings (Assembly bills; the action is stored with its text and date, only its classification is empty; see below), and **404s for the 2027 vote zip files** (A2027 and S2027 do not exist yet; the 2026 database zip and the 2026 vote zips answer 200). Report how many of each you see.
3. **At 2 h, 6 h and 10 h since the trigger**, post a short status note (last log line, bills stored so far if readable); start nothing else. Stopping the task is not yours or mine to decide: ddp-sync stops a stalled run itself after 45 minutes without a log line; a slow one that still logs is left running unless Ramon's own go says stop.
4. **Unexpected counts:** stop and report if, after the run, there are **0 bills**, **0 vote events**, **0 roll calls with named voters**, or any bill the load rejects. I give no bill-count band (no source for the size); report the number and I read it.
5. **Do not** re-trigger the state, rerun the archive by hand, or trigger anything else on a failure. The pipeline's own **archive retries** (two, then an alert) are not mine to stop; report what they do.

## Part 3. What you report (one `report-nj-first-scrape-OPEN-1029-<date>.md` at the end)
Run id; the image revision and scrapers/core commits; start and end time and **duration** (scrape, load, archive separately); **counts for session 222** (bills, vote events, documents/versions stored, files, errors) and the **failed** count; **the vote-label counts as stored**: for the New Jersey vote events, how many `passage`, how many unlabelled, and the distinct motion texts carrying `passage` (I expect only `3RDG FINAL PASSAGE`, plus nothing for concurrence); whether the unmatched-voter / people check printed anything (names and counts); the count of `WITHDRAWN APP` warnings and of 404s; the **archive result** (documents archived, text extracted, duration, retries, any 401 or 403); any alert posted; the restore point; Part 0c's three queries again.

## What the data will look like (so nobody is surprised)
* **WITHDRAWN APP (unknown action).** The scraper's action table has no entry for the history code or text `WITHDRAWN APP`, so it logs a warning and **stores the action anyway** with its text, date and chamber, classification empty (read in `scrapers/nj/bills.py`, `categorize_action`; code read only, not verified on stored data). Action history is not lost; only the classification is missing. Whether the missing label changes a bill's stage is a Mac-side measurement after the scrape.
* **LegBot is 2027-only (Ramon 12-08: "i still only want 2027 legbot summaries").** New Jersey's session 222 started 2026-01-13, so no LegBot run is wanted or authorized from this scrape (`legbot_replica` stays false).
* The 2027 vote zips do not exist yet: the 2027 floor votes arrive on later scrapes.

## Rollback
**None for the data** (an upsert into RDS), by design for a first scrape. The restore point from Part 1 is the reference. If the stored data turns out wrong, a New Jersey-only clean-up or a rescrape is a new request with its own go.

## Not authorized
Any other state; `skip_people_check`; `full=true`; any session other than `222`; a retry or a second trigger; any LegBot run or `legbot_replica` change; any session-row change in the broker; Voatz; a broker release; any recompute or relabel; `replica_routing`; a `timing.nj` entry or any ddp-sync config change, deploy or restart; an image build or registration; a manifest change; a people load or refresh; stopping or killing the task by hand.

## What I check on the Mac side after your report (all read-only)
* **Replica lag first** (the New Jersey rows' write time against your load time), then the counts against your report.
* **Stage 3:** `quality_check.py --structural nj` (limits: unresolved attribution 4.7%, versions with no stage 5.5%), then the Stage 5 **govbot** check `quality_check.py --coverage nj 222` (the public `govbot-data/nj-legislation` as the comparison).
* **The Mac half of the probe re-run with `--import`** against a throwaway database (gates H and J get a real result now that people and bills are stored).
* **Bill stages:** `validate_bill_stages --jurisdictions nj` (action order oldest first, no impossible stage sequence, passed-one-chamber near the recorded passage votes; and whether the `WITHDRAWN APP` bills read wrongly; New Jersey has no per-state reader in the broker today).
* **The recheck for BROKER-688 (scorecard rule, live, `verified=False`):** the stored passage labels only on `3RDG FINAL PASSAGE` (and the override and failed-passage cases the probe did not contain: any `OVERRIDE` vote, any failed final passage), then the **list of votes that count, for Ramon's approval**; only then can staff set `verified=True`.
* Text checks over every comparison, version order, not-a-version papers, outlines, the readiness check and the sample LegBot run in dev follow in their own steps. The session codes (`220`, `221`, `222`) for the later session-rows request.

Tickets: OPEN-1029 (go-live), OPEN-1039, OPEN-1175, OPEN-1383, OPEN-1157, BROKER-688, BROKER-465, SYNC-223, OPEN-477, OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
