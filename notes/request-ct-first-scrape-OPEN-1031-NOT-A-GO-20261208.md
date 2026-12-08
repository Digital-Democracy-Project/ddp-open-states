# REQUEST (NOT A GO): Connecticut first scrape, ONE run, once. Step 3 of 3 for Connecticut. OPEN-1031 (epic OPEN-146). 2026-12-08, PM session (/onboard-state CT)

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming Connecticut and this scrape. Part 0 is read-only and needs no go. Modelled on `request-in-first-scrape-OPEN-1085-NOT-A-GO-20261208` and `request-wi-first-scrape-OPEN-1025-NOT-A-GO-20261208`.

## What I need from you
1. **Part 0, read-only, now:** the reads below (paste the lines).
2. **Part 1, only under a go naming Connecticut and this scrape, and only after the two earlier steps are DONE and read back:** one `POST`, no retry, then the reports in Part 3.
3. **Part 2:** while it runs, status notes at the hour marks; at the end the report in Part 3. Then stop and wait for `reply-verified-ct-first-scrape`.

## Order (three Connecticut notes; each complete on its own)
1. `request-ct-people-load-OPEN-1031-NOT-A-GO-20261208` (22b5d41; 469 files, trial then real load, each its own go). 2. **Manifest advance and cloud lists: there is no request note for this yet.** The draft PR is ddp-open-states #675 (head 5820f4b2, held; Ramon accepted its four inputs on 12-08 as relayed, which is not a go): its four lines are `status probing -> scraping`, `people_refresh true`, `archive.enabled true`, `cloud_path true`, and ddp-sync's two cloud lists need `ct`. A `request-ct-manifest-advance-and-cloud-lists-...` note follows when the PR is ready for review; until then this step cannot be done. 3. **This note.** **It holds until both earlier steps are DONE and read back:** ddp-sync answers 409 for a state with no legislators in production, and a `probing` state answers 404 (not a scrape target).

## Why (plain words)
Connecticut has never been stored in production: no bills, votes or documents anywhere (Mac replica 12-08: 0 bills, 0 sessions, 0 people). Every later checklist step (Stage 3 gates, the govbot check, bill stages, the motion rules, the scorecard rules BROKER-741, text checks, a sample LegBot run) needs stored Connecticut data. The v158 re-probe (12-08, YELLOW) passed gate D over FTP for 3 bills and 20 votes only.

## IMPORTANT: what this scrape will and will not give (read before the go is written)
* **Vote labels will be wrong from this scrape, and the data motion rules need will NOT be stored.** The votes scraper hard-codes `classification = passage` on every roll call and sets `motion_text` to only "Senate/House Roll Call Vote N". In the probe's 20 votes, 11 of the 20 "passage" votes failed. The roll-call PDF's header text (what each vote is on) is read and thrown away. **The fix is OPEN-1434, scrapers PR #503 (head 6997553a, NOT merged, extras only: it keeps `ct_roll_call_header`, `ct_necessary_for`, `ct_necessary_count`, `ct_taken_on`).** If this scrape runs on an image without #503, a later rescrape of the whole session is needed to get that text (another multi-hour run). **Recommendation: the PM reviews and merges #503 and a new image is released (the human's one command) BEFORE this scrape.** Whether to wait is Ramon's call; the go must say which image.
* The real layout of the PDF header text is unverified (no real Connecticut vote PDF text is stored anywhere); the first scrape's stored extras are the real test.
* The relabel/motion rules and BROKER-741 (scorecard rules) cannot start until real header text is stored.

## The code (name it in the report)
* **Image:** the **newest ACTIVE** `ddp-scrapers` revision at the go. On 12-08 that is **v158 = revision 155** (per the PM; I cannot read ECS). **Gate A:** name the active revision and its scrapers commit and prove `git merge-base --is-ancestor 7a52d679 <scrapers sha>` (scrapers #496, OPEN-1404, header normalisation; without it the committee read dies with `KeyError: 'comm_code'` as on v157); if not an ancestor, **stop**. If the go says the image must carry #503, also prove its merge commit is an ancestor; if not, **stop**. **Your host cannot read ECS** (your notes ffd771d, 266fce5): the **PM session reports the active revision and the ancestry proofs in its go note or a report note**, and you quote it. If neither exists, stop.
* ddp-sync at or after the commit your 12-08 report names as deployed (`b15b758` or newer) with the Connecticut manifest entry read (Part 0d); say the core commit the active image carries.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/ct?sessions=2026`
* **The whole 2026 session in one run** (the SYNC-181 trigger path), no `full=true` (Connecticut has no watermark, its bills scraper takes no `start=`, `scrape.start_filter: false`, so every run walks the whole session), **no `skip_people_check`**, no other argument, **no retry**.
* `sessions=2026`: the scrapers' list marks `2026` ("2026 Regular Session", 2026-02-04 to 2026-05-06) as the only active session. Naming it stops a later flip from changing what this run reads.
* **2027 caveat (unverified):** the scrapers' list has **no 2027 entry**, and the 2027 session dates are not stored anywhere I can read (see the ticket's 12-08 comment). The session list is read from the legislature's year menu; when that menu adds 2027 before our list has an entry, what the scraper does with an unknown session is not verified. **Run this scrape before any 2027 entry or placeholder is added, and say in Part 0e if you know when the site's year menu changes (you cannot; I ask only whether any Connecticut run has logged an unknown-session line).**
* **FTP:** the bills scraper reads four CSVs and the bill-text folders over `ftp.cga.ct.gov` and the votes scraper lists its PDF folders over FTP (data ports 1024-65535; Ramon's console rules, OPEN-1041, closed with the v158 probe: 6 data connections on ports 63816-63821). The vote PDFs themselves are read over https.

## Gates (Part 0 proves each; stop if any fails)
1. **People loaded** (note 22b5d41 done and read back; a 409 from the trigger means stop and report).
2. **Manifest rolled out** (`ct` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host file; the manifest request done and read back). A `404` "Unknown target" means it is not: stop.
3. **No Connecticut run in flight** (a 409 = a run or archive holds the lock = stop and report; never `skip_people_check`).
4. **Outside the windows (UTC):** not Sunday from 02:00 or within 20 minutes of it; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or of a weekly slot (12:00 UTC days). Connecticut has **no `timing` entry**, so (as for Indiana) the scheduler should not start a Connecticut run of its own: **Part 0d asks you to confirm that from ddp-sync's schedule file** (I have not verified it for Connecticut). Suggested: start between 13:00 and 16:00 UTC on a weekday.
5. **Image proven** (Gate A) and Connecticut's **`legbot_replica` is false** (no LegBot hand-off is expected or authorized; the archive hook only hands sessions to LegBot whose dates are readable and not finished, and `2026` ended 2026-05-06).
6. **Restore point recorded:** RDS latest restorable time if you can read it, else "now" UTC. (Loads are upserts; there is no data rollback.)
7. **No Connecticut probe running at the same time** (the PM session says so).

## Expected duration: the size is UNKNOWN
**I do not know how many bills the 2026 session has** (nothing stored; no live read of any Connecticut site is allowed from the Mac). The only measure is the v158 probe: **11.43 s a bill** (3 bills in 34.3 s, paced by the scrapers' 20-requests-a-minute limit `SCRAPELIB_RPM`), plus the votes scraper's own PDF requests at the same pace (about 3 s each; the probe's cap stopped at 20 vote events, so the real vote count is unknown). At 11.4 s a bill: **1,000 bills is about 3.2 h, 2,000 about 6.4 h, 3,000 about 9.5 h, before votes, load and archive.** This is arithmetic from three bills, not a measured size; the report's real bill count and duration are the data. There is no hard time limit on the run: the shared 12 h limit is **one "still running" alert, not a stop** (OPEN-477); ddp-sync stops a run only after 45 minutes with no new task-log line. The manifest `scrape.timeout_s` 21600 is the Mac wrapper's ceiling and is not a measured value for Connecticut (whether the Fargate path reads it is not verified: Part 0d). **To keep the first scrape bounded in time the go should name a decision hour (my suggestion: 10 h): at that mark the prod agent posts the status and the rate, and Ramon says in his own words to let it run to the alert or to stop it.** Stopping or killing a task by hand is not yours or mine to decide.

## Part 0. Read-only reads (now; paste the lines)
0a. The active `ddp-scrapers` revision, its scrapers commit and core commit, and the Gate A proofs (or the PM's report of them, quoted, if your host cannot read them).
0b. In flight now: ddp-sync locks and Fargate tasks, and the next scheduled starts.
0c. Connecticut in production, baselines (expected all zero; Mac replica 12-08: all zero):
```sql
SELECT s.identifier, count(b.id) AS bills FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ct/government' GROUP BY s.identifier ORDER BY 1;
SELECT count(*) AS vote_events FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ct/government';
SELECT count(*) AS ct_docs FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ct/government';
```
0d. The ddp-sync log line that states a run's ceiling; that `ct` is a known trigger target once the manifest is rolled out (read-only: do not trigger); and that ddp-sync's schedule file has no `openstates_scrape.timing.ct` entry and no scheduler path that starts a `scraping` state without one.
0e. Confirmation that no ddp-sync restart is planned within 12 hours after the intended start (a restart marks the in-flight run orphaned and resumes it); and whether any Connecticut run has ever logged an unknown-session line (none expected).

## Part 1. The scrape (only under a go naming Connecticut and this scrape)
Gates above, all met; restore point recorded. One call, `POST /ddp-sync/v1/trigger/openstates-scrape/ct?sessions=2026`. **Paste the HTTP answer, the run id and the start time.** A 409 or 404 means stop and report. **No retry, ever, from this note.**

## Part 2. Stop rules while it runs (stop = trigger nothing, post a note, wait for me and Ramon)
1. **Stop and report** on any **401, 403, 429 or challenge page**, any **FTP error or timeout** (a data-connection timeout is the earlier firewall failure: quote the line and the time since start), **any other error** or traceback, or when ddp-sync marks the run failed or stalled.
2. **At 2 h, 6 h and the decision hour (10 h)** since the trigger, post a status note (last log line, bills stored so far if readable, the rate, and the projected end from the real rate); start nothing else. A stalled run is stopped by ddp-sync after 45 minutes with no log line; a slow one that still logs is left running unless Ramon's own go says stop.
3. **Unexpected counts:** stop and report if, after the run, there are **0 vote events**, **0 roll calls with named voters**, or any bill the load rejects. I give no bill-count band (no source for the size): report the number and I read it.
4. **Do not** re-trigger the state, rerun the archive by hand, or trigger anything else on a failure. The pipeline's own **archive retries** (two, then an alert) are not mine to stop; report what they do.

## Part 3. What you report (one `report-ct-first-scrape-OPEN-1031-<date>.md` at the end)
Run id; the image revision and scrapers/core commits; start and end time and **duration** (scrape, load, archive separately); **counts for session 2026** (bills, vote events, documents/versions stored, files, errors) and the **failed** count; **the vote-label counts as stored** (how many `passage`; expected: every vote `passage`, with the extras keys present only if the image carries #503, and for those a count of how many vote events have a non-empty `ct_roll_call_header`); whether the unmatched-voter / people check printed anything (names and counts); the **archive result** (documents archived, text extracted, duration, retries, any 401 or 403); any alert posted; the restore point; Part 0c's three queries again.

## Rollback
**None for the data** (an upsert into RDS), by design for a first scrape. The restore point from Part 1 is the reference. If the stored data turns out wrong, a Connecticut-only clean-up or a rescrape is a new request with its own go.

## Not authorized
Any other state; `skip_people_check`; `full=true`; any session other than `2026`; a retry or a second trigger; any LegBot run or `legbot_replica` change; any session-row change in the broker; Voatz; a broker release; any recompute or relabel; `replica_routing`; a `timing.ct` entry or any ddp-sync config change, deploy or restart; an image build or registration; a manifest change; a people load or refresh; stopping or killing the task by hand.

## What I check on the Mac side after your report (all read-only)
* **Stage 3:** `quality_check.py --structural ct` on the replica once it has caught up (limits: unresolved attribution 4.7%, versions with no stage 5.5%), then the Stage 5 **govbot** check `quality_check.py --coverage ct 2026` (public `govbot-data/ct-legislation` as the comparison).
* **Bill stages:** `validate_bill_stages --jurisdictions ct` (action order oldest first, no impossible stage sequence, passed-one-chamber near the recorded passage votes).
* **Votes and motions:** distinct stored header texts (if #503 was in the image) with label and pass rate: the input for the Connecticut motion rules (a new OPEN ticket) and BROKER-741 (scorecard rules). Text checks over every comparison, version order, not-a-version papers, outlines, the readiness check (request 12-08) and the sample LegBot run in dev follow in their own steps.
* The Connecticut session code `2026` against the broker's session-code pattern for the later session-rows request.

Tickets: OPEN-1031 (go-live), OPEN-1404 (#496), OPEN-1434 (#503), BROKER-741, OPEN-477 (12 h alert), OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
