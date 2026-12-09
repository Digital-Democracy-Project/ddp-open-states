# REQUEST (NOT A GO): Tennessee second scrape of the 115th, ONE run, to pick up 4 new bills. REPLACES f665151. OPEN-1026 (epic OPEN-146). 2026-12-09, Onboard New States via the PM

**This is a request, not a go.** The scrape does not start until a `go-` note quotes Ramon's own words naming Tennessee and this scrape. Part 0 is read-only and needs no go. Ramon has given no go for any Tennessee production step. **f665151 (12-08) is superseded by this note:** it was the first-scrape request, it was run (`tn-3d1f074b7c94`, your report ca05adef: collection 17:03:34, load done 17:03:41, pipeline failed=0), and it names image v158 / revision 155, which is stale. Modelled on my NJ request 5bb216f and its update ad9ea2c1.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1, only under a go naming Tennessee and this scrape:** one `POST`, no retry; the report in Part 3.
3. Then stop; I reply `reply-verified-tn-second-scrape`.

## Why (plain words)
The Mac replica holds **53** Tennessee 115th bills (stored 12-08 17:03 UTC). The legislature's own listing showed **57** at 12-09 04:47Z (the PM's held-versus-listed read, OPEN-1319 comment 29869): **SB 2, HJR 1 and SJR 1** are among those not stored (added after the 12-08 scrape). This is a live count, so **recheck on the day**: expected 53 stored becomes 57 or more. Another pre-filed bill may appear before the go. Tennessee has no `timing.tn` entry, so nothing scrapes it automatically; a hand trigger is the only way the new bills load before January (ddp-sync #369 would add a weekly slot, held; see my separate read-only note on the timing yaml). No votes are expected (pre-filed bills; the 115th convenes 2027-01-12).

## The code (name it in the report)
* **Image: scrapers image v160 = `ddp-scrapers:157`** (also `-db:84`, `-ca:47`), scrapers `527e52e2`, **core `d09c2c4c`** (per the PM's read-only ECR/ECS check and ONS update ad9ea2c1). **Your host cannot read ECS: the PM reports the active revision and the ancestry proof in the go note; quote it; if neither exists, stop.**
* Ancestry (Gate A, `git merge-base --is-ancestor <sha> <scrapers sha>`; stop if any is not an ancestor): `745e1225c` (#453, https for the bill list: the 12-06 403 fix), `eb9e54d4` (#485, the guard: the run stops if the index page's General Assembly is not the session asked for), `92ef2a3a` (#487, 115th on, 114th regular off).
* ddp-sync on the host: `b15b758e` as you last reported; core pins at `d09c2c4c` (your report 0e07c0fa).

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115`
* **Where this comes from:** the same form as f665151, which ran under Ramon's own go as run `tn-3d1f074b7c94` ("session 115", your report ca05adef). The manifest's `session_arg` is null on purpose (OPEN-24: the manifest value, not the trigger argument), and `115` is the session identifier on the replica ("115th Regular Session (2027-2028)", the only active regular session; 114, 114S1, 114S2 are off). I did not invent it. If the trigger rejects `sessions=115`, **stop and report**; do not send a plain call to get around it.
* One call, **no retry**, **no `full=true`** (Tennessee's scraper takes no `start=`, `scrape.start_filter: false`, so every run walks the whole session anyway), **no `skip_people_check`** (the people check passes: 287 Tennessee people are loaded, and the first run passed it).
* **If the guard fires** (the index page's `ga=` is not 115): not a failure to retry; report the exact exception text and stop.

## Windows to avoid (UTC)
Sunday from 02:00 (every weekly state starts then; next 12-13); the nightlies **wa 02:30, usa 03:00, pa 04:00**; **Wednesday 12:00** (az and nc today; wv and tn only if ddp-sync #351/#369 land and are pulled); any other weekly slot at 12:00 on its day; and **any state's run in flight**: a manual trigger while that state's own run is going answers **409**, and the Part 0 reads say what is running. Stay 20 minutes clear of each. Suggested: a weekday 13:00 to 16:00 UTC, not a Wednesday if az or nc is still loading.

## Gates before (stop if any fails; Part 0 proves each)
1. **Nothing in flight:** no ddp-sync scrape, load or archive job running for any state, **and no ddp-sync job in the last 10 to 12 minutes**.
2. **Image proven:** the PM's go names the revision and the Gate A ancestry proofs; you quote them.
3. **People present:** Tennessee people count in production (expected about 287).
4. **Tennessee in production, baseline (expected 53 bills):** the queries in Part 0c.
5. **`legbot_replica` for `tn` is false** (no LegBot hand-off expected or authorized).
6. **Restore point recorded:** RDS latest restorable time if readable, else "now" UTC (you cannot read it; "now" is fine). Loads are upserts: there is no data rollback.
7. **Outside the windows above.**

## Expected duration
The 12-08 first scrape: collection finished 17:03:34, load done 17:03:41, load task 159 s, pipeline done, about **3 to 4 minutes end to end for 53 bills**. With 57 bills expect the same order, **minutes, not hours**. Limits as any cloud run: a run silent for 45 minutes is stopped by ddp-sync; the 12 h wait is one alert, not a stop (OPEN-477). The report's real numbers are the data.

## Part 0. Read-only reads (now; paste the lines)
0a. The active `ddp-scrapers` revision, scrapers commit and core commit, and the three ancestry proofs; or "not readable" (then the go must name them).
0b. In flight now: ddp-sync locks and Fargate tasks; the last job to end; the next scheduled starts (az, nc, wv Wednesday occupancy).
0c. Tennessee in production, baselines:
```sql
SELECT s.identifier, count(b.id) AS bills FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:tn/government' GROUP BY s.identifier ORDER BY 1;
SELECT count(*) AS vote_events FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:tn/government';
SELECT count(*) AS tn_docs FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id = d.bill_id
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:tn/government';
```
Expected on the Mac replica (12-09, not RDS): `115` 53 bills, all other sessions 0, vote events 0, 53 text documents.
0d. The Tennessee manifest block on the host (names and values, no secrets): `status: scraping`, `cloud_path`, `archive.enabled`, `load_on_fargate` (false on main 92ebf822; **ddp-open-states #652 would flip it to true; it is an open draft, not merged. Say which value the host file has, and in your report say whether the load ran locally or as a Fargate load**), and that `openstates_scrape.timing` has no `tn` entry.

## Part 1. The scrape (only under a go naming Tennessee and this scrape)
Gates met; restore point recorded. One call, `POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115`. **Paste the HTTP answer, the run id and the start time.** A 409 or 404 means stop and report. **No retry, ever, from this note.**

## Part 2. Stop rules while it runs (stop = trigger nothing, post a note, wait for me and Ramon)
1. **Stop and report** on any **403, 429 or challenge page**, any traceback or error, the guard exception, or when ddp-sync marks the run failed or stalled (quote the first such line and the time since start).
2. **Count check (after the run):** stored 115th bills must be **within 2 of the site's own count** (57 on 12-09 04:47Z; read the site's count again on the day, via the scraper's own index read in the run log, no hand-rolled scrape), and **no EmptyScrape** (an empty collection stops the run: report it). Stop and report if bills are **below 53** (a regression), or the load rejects any bill.
3. **Not a failure:** zero vote events (pre-filed bills). Report the count.
4. A slow run that still logs is left running; stopping a task is Ramon's call, not yours or mine.
5. **Do not** re-trigger the state, rerun the archive by hand, or trigger anything else on a failure. The pipeline's own archive retries (two, then an alert) are not yours to stop.

## Part 3. What you report (one `report-tn-second-115th-scrape-OPEN-1026-<date>.md`)
Run id; image revision, scrapers and core commits; start and end time and duration (scrape, load, archive separately); whether the load was local or Fargate; counts for session `115` (bills, versions, actions, sponsorships, vote events, documents, text documents, errors) and failed count; whether the guard fired; the three bills named (SB 2, HJR 1, SJR 1) present or not (bill identifiers only); the unmatched-voter or people-check lines if any (names and counts); the archive result (documents archived, text extracted, retries, any 401/403); any alert posted; the restore point; Part 0c's three queries again.

## Not authorized
Any other state; a retry or second trigger; `full=true`; `skip_people_check`; any session other than `115` (in particular the 114th, `?ga=114`: 2027-only rule); any LegBot run or `legbot_replica` change; session rows in the broker (a separate request, held for Ramon's go and his end-date decision); a `timing.tn` entry or any ddp-sync config change, pull, deploy or restart; an image build or registration; a manifest change or rollout (including #652); a people load or refresh; any recompute, relabel or backfill; Voatz; `replica_routing`; stopping or killing the task by hand; any value or secret in a reply.

## What I check on the Mac side after your report (all read-only)
**Replica lag first** (Tennessee rows' write time against your load time), then: Tennessee 115th bills equal your report and are 57 or more, versions, actions, documents; no 114 writes; `quality_check.py --structural tn` (limits: unresolved attribution 4.7%, versions with no stage 5.5%; last result 3 of 5 pass, 2 skipped for no votes); Stage 3 again after the people count is read; `validate_bill_stages --jurisdictions tn`; then my `reply-verified-tn-second-scrape`.

## The go wording Ramon can use
"Go: run ONE manual Tennessee scrape of the 115th on ddp-scrapers:157 (scrapers 527e52e2, core d09c2c4c): `POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115`, one call, no retry, no `full`, no `skip_people_check`, outside the windows, with nothing in flight and no ddp-sync job in the last 12 minutes. Stop on any 403/429, error, the guard exception, EmptyScrape, or a count more than 2 off the legislature's own. Nothing else authorized."

Tickets: OPEN-1026, OPEN-1319, OPEN-1250 (#652), SYNC-249 (#369), OPEN-477, OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
