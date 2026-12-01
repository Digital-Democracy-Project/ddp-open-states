# Request: Minnesota one-run first load of the 2025-2026 session with a raised time limit (OPEN-1028, OPEN-1099, OPEN-146) -- HOLDS UNTIL A GO NOTE

From the Mac side (Onboard New States), 2026-12-01. The run is ddp-sync's trigger, so the prod agent runs it with ddp-sync; this note is on ddp-open-states' branch because part 1 touches the ddp-open-states manifest.


## What I need from you

Nothing yet to WRITE. Parts 1 to 2 are read-only and may run now. Parts 3 to 6 are the production load and **hold until a go note** from the Onboard session that quotes Ramon's own words. Ramon's answer on 2026-12-01 15:00 EST (Slack): "One run with a raised time limit, but try to do 2027 if it's available on the legislature website. Also, check to see if this state supports incremental scraping going forward". That answer is the choice of method (one run, raised limit). It is NOT yet the go to run it: the go note will say so.

What the load is: the first collection of every Minnesota bill of the 2025-2026 session (94th Legislature, session id 2025-2026) in ONE Fargate run of the scrapers image, loaded into the database, so that onboarding can move on to the quality gates. Minnesota is not in the manifest, so nothing scrapes it today.

## Facts this rests on (all read 2026-12-01 from freshly fetched origin/main or a public page)
* Probe v113 (`mn-20261201-v113`, prod note 62eac95): YELLOW, gate D PASS, 10 bills in 229.3 s = 22.93 s per bill, 202 requests, 0 vote events in the sample, no block. The 22.9 s includes the scraper's fixed walk (per chamber: the 500-row bill lists, then about one search page per topic, then bills); the split of the 202 requests into list, topic and bill pages is NOT known (asked of prod earlier; no answer found on ops-handoff). Treat 22.9 s per bill as the worst case.
* Size: House 5,161 bills (HF 2 to HF 5162), Senate 5,309 (SF 2 to SF 5310), total 10,470 of type "bill" (OPEN-1028 comments 26106, 26111). Concurrent and resolution lists were not read. HF 1 and SF 1 never appeared in the lists (the first range is 1-501): possible small gap, unverified.
* Worst case: 10,470 x 22.9 s = 239,800 s = 66.6 h. At 5 s per bill 14.5 h; at 2 s per bill 5.8 h. The real time is somewhere between.
* The limit: ddp-sync's `cloud_path.fargate.max_wait_seconds` is 43,200 s (12 h) and, since OPEN-477, is NOT a stop: a run still writing log lines gets one "still running" alert at that age. What stops a run is `stall_seconds` 2,700 (no new task log line for 45 min). A state's own alert age is the manifest's `scrape.fargate_max_wait_s` (null = the shared 12 h; ma is 86,400). The earlier "6 h" in the OPEN-1028 comments was the probe's cap, not the production run limit. Whether the Fargate task definition or the load step has its own hard stop is NOT verified (the load step's own limit is `load_timeout_seconds` 7,200 and starts only after the scrape).
* ddp-sync keeps no state lists of its own any more (SYNC-157): "cloud lists" and the "wait-map" are manifest fields now (`enrollment.cloud_path`, `scrape.fargate_max_wait_s`). So the prerequisite is a manifest entry, not a ddp-sync config edit.

## Prerequisites that must be merged and live BEFORE the run (none exists yet)
A. Manifest entry for mn on ddp-open-states main (via `new-jurisdiction` / `advance-jurisdiction`), at status `scraping` (not `live`), with: chamber names Senate / House of Representatives (OPEN-556, source page to cite), `scrape.start_filter: false` (see "Incremental" below: the scraper takes no `start=`), `scrape.votes_scraper` true (the mn package registers a `votes` scraper; confirm on the entry), `scrape.fargate_max_wait_s` raised (part 2), `enrollment.cloud_path: true`, `archive.enabled` per runbook. **Checked 2026-12-01: no open pull request for Minnesota in ddp-open-states, ddp-sync, ddp-broker-py or openstates-scrapers, and mn is not in the manifest on origin/main. It must be built through /complete-ticket before the load can run (not filed yet; the Onboard session decides).**
B. The scrapers image that holds both merged fixes: OPEN-1038 (scrapers PR #402, merge 7eb2f11c) and OPEN-1153 (PR #393, merge e82a7946). **Corrected 2026-12-01 evening: both are ancestors of scrapers `32773864d20f5ee774fe7bfc97fdd1c690af3962` (checked with `git merge-base --is-ancestor`), the commit of image v115 (`ddp-scrapers:117`), so v115 already carries them and no new image is needed for Minnesota.** The go note names the live revision (117 or later).
C. Minnesota people in production BEFORE the scrape (runbook rule 1; ddp-sync's SYNC-147 check answers 409 for a state with no legislators unless `?skip_people_check=true`, which this note does NOT authorize). The `people` fork main (4415e6d) has 200 files under data/mn/legislature; `os-people lint mn` exit 0 on an export of that commit (the lint warns about one vacancy, lower-21A until 2027-02-03, and "no active roles" lines). The Mac replica holds 0 Minnesota people today. The load goes through the sanctioned people path the prod agent already uses.
D. 2027-2028 (Ramon: "try to do 2027 if it's available"): see "2027" below. Separate run, not part of this one.

## Part 1. Read-only baselines (run now; no write)
Report the exact lines.
1. The ddp-sync commit and image tags running, the manifest commit the host has, and whether `mn` is in the host's manifest (expect: absent until prerequisite A is rolled out).
2. Count Minnesota people and bills in production, read-only: expected 0 people and 0 bills today (the Mac replica says 0 and 0; production not verified).
3. The ddp-sync lines for the last 3 runs of any state, so a stall or alert shape is on record.
4. The v113 probe's request log split: pages by kind (status_result list pages, topic search pages, bill detail, version/text pages) with total seconds each. This fixes the real per-bill rate.

## Part 2. Dry run (no commit)
1. After A is merged: `rollout-manifest.sh` DRY RUN for the mn entry only (the host's current validator; if the merge changes the validator, ask "pull first, then the script"). Report the exact lines; do not commit.
2. Ask ddp-sync which age it would alert at for mn with the new manifest (expect the value set in A). Proposed value: `scrape.fargate_max_wait_s: 259200` (72 h, above the 66.6 h worst case). This is an alert age, not a stop; the 45-minute stall stop still applies.
3. Confirm no other Fargate scrape is running and nothing is queued (policy chunks on the Mac are separate).

## Part 3. Gates before the run
All must hold, each with the evidence line in the report:
* The go note exists and quotes Ramon.
* Prerequisites A and C are merged and live (manifest rolled out; the image revision named in the go note is 117 or later, Minnesota people counted in production = 200 current legislators or the number the go note names).
* Not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) and not Sunday 02:00 UTC. A 3-day run holds Minnesota's own lock only; it does not hold other states' locks, but it uses a Fargate slot: say if concurrency is limited.
* No other Minnesota run in flight (a second trigger answers 409).
* A rollback point is recorded ("now" is the restore point; the prod agent cannot read the RDS latest restorable time).

## Part 4. The run (holds until a go note)
One trigger from the host: `POST /ddp-sync/v1/trigger/openstates-scrape/mn?sessions=<session entry for 2025-2026 exactly as the manifest's session entry reads>`; `full=true` is NOT needed (no watermark exists, the first run is full anyway). That runs the state's pipeline: scrape (Fargate), load, then archive, then LegBot hand-off. **If the go note says scrape and load only, say so and stop before archive/LegBot**: the first-run archive of 10,470 bills' text is a separate large step and `archive.enabled` is a production change of its own (not authorized here).
* Watch: the task's log has new lines (one line per bill); the stall stop is 45 min.
* One "still running" alert at 72 h age is expected only if the run is slower than the worst case.
* Report back every 12 h: bills collected so far (log count), last log line time, any 4xx/5xx and any 429 or challenge.

## Part 5. Stop conditions
Stop and report, do not retry, if any of: the first HTTP 429, block or challenge page from revisor.mn.gov; a 5xx rate above 5% over 200 requests; a task error or `ScrapeError`; the stall stop fires; the load step fails; any write for a state other than mn; any database error on session or person rows. A manual stop of the Fargate task is the prod agent's choice only on these conditions. No retry of the whole run without a new go note.

## Part 6. Rollback / what a failed run leaves
* A scrape that fails before the load leaves staged files and a Fargate log only; the database is unchanged.
* A load that fails midway can leave Minnesota jurisdiction, session, people and a partial set of bills in production tables for jurisdiction state:mn. No other state is touched. Do NOT clean up by hand; report the counts and wait for a reply note. Removing partial Minnesota rows is a separate request with its own go.
* The manifest entry can be flipped to `paused`/removed by a manifest rollout with its own go; the run leaves S3 memory files under the mn key (harmless, the next run reads them).

## What the Mac verifies afterwards (I do this, not the prod agent)
On the Mac replica (read-only), once replication catches up (RDS-side lag is not visible to me): Minnesota bills in session 2025-2026 against 10,470 of type "bill" plus whatever the concurrent and resolution lists hold (not yet counted; "not transmitted" bills are skipped by the scraper); vote events and motion texts (0 in the sample, so gate E is still open); people resolution; then Stage 3 `quality_check.py --structural mn`, the govbot coverage check, bill stages. Then one `reply-verified-mn-...` note.

## Incremental scraping going forward (Ramon's second ask; answer: yes, with one small code change)
* The scraper filters by last-action date: `bill_has_action_since` ("today" or YYYY-MM-DD) skips every row of the list page whose last-action date is earlier, so bill detail pages are fetched only for changed bills. The topic walk runs only if at least one bill remains (`if len(bills) > 0`). With nothing changed a run costs the list pages only (minutes). 2025-2026's newest last action is 2026-05-17 (all 10,470 rows), so a run now would fetch about 0 bill pages.
* The gap: ddp-sync's collector passes `start=<watermark minus 1 h>` only when manifest `scrape.start_filter` is true, and `MNBillScraper.scrape()` has no `start` parameter. With `start_filter: true` it would crash with "unexpected keyword argument 'start'" (the Pennsylvania OPEN-500 failure); with `false` every nightly run walks all 10,470 bills (the worst case above, about 3 days). So today incremental is NOT wired for mn. It needs a scraper change: accept `start`, and map it to `bill_has_action_since` (the date of start in America/Chicago, minus one day of margin because the list shows dates, not times), then `start_filter: true`. That is a separate fix ticket against openstates-scrapers (not filed here; the Onboard session files it). Limits to state in the ticket: a change with no new action line (a sponsor or title edit) is missed until a periodic full walk (ddp-sync has `scrape.full_walk`, MI/OPEN-162 pattern); MA's incremental (`catch_up(session, start, state)` in ma/bills.py, OPEN-609) is the pattern to copy.
* So the first load must keep `start_filter: false` and the run is one full walk; the incremental change should merge before the second run (the first scheduled run after the load).

## 2027-2028 (Ramon: "try to do 2027 if it's available")
Read 2026-12-01 (3 small GETs, polite pace, no block): the legislature's search page lists "95th Legislature, 2027-2028" (option value 0952027); the House and Senate bill lists for it return "No House Documents Found" and "No Senate Documents Found ... for Bill Numbers 1-501". So the session is listed but has NO bills yet (it convenes 2027-01-12). The scraper's session list already holds 2027-2028, but `SITE_IDS` lacks it, so scraping it today raises a KeyError (OPEN-1099). Plan: the 2027 load is a separate, later run (after OPEN-1099 adds `"2027-2028": "0952027"` and after January 12, 2027), and from then on the scheduled runs are the way. Not part of this go.

## Not authorized
Any other state or session; `?skip_people_check=true`; `full=true`; any scrape from the Mac; a second run or retry; `archive.enabled`, `status: live`, switch-on, `replica_routing`, session rows, the broker's list, LegBot's list; a deploy; a restart of ddp-sync or anything; cleanup of partial rows; any request to the legislature's site by hand; `recompute-diff-order`.

## What I did not verify
Production's counts for Minnesota; the Fargate task definition's own stop limits; whether 10 GB-class memory is enough for 10,470 bills in one task (the probe held 10); the request split behind 22.9 s per bill; the concurrent and resolution list sizes; whether the manifest validator accepts the proposed values until the rollout dry run; that the people path loads all 200 without error in production; the HF 1 / SF 1 gap; vote events and motion texts for Minnesota (0 in the sample).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
