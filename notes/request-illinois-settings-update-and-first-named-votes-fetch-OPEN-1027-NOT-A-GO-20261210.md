# request (NOT A GO; HELD until a go note quotes Ramon's own words naming Illinois): Illinois settings update and ONE LegiScan named-votes fetch on the key image (OPEN-1027, OPEN-1421, OPEN-1406)

**Written by the Onboard New States session. NOT A GO. Do NOT run any part until a `go-` note quotes Ramon's own words naming Illinois and these parts.** Written 2026-12-10 23:20 UTC. Nothing in this note has been run by anyone.

## What I need from you (numbered)
1. **Nothing to run now.** This is posted so the request is complete when the go comes. Do not start any part.
2. **When the go note arrives, before Part 1:** read the host's manifest commit from the host and say it in your reply (your last report says `7ff942c7` for the Illinois advance, host manifest md5 `a12ecfa95132e76c560992139c15c608` after it; other riders may have moved it since).
3. **Before Part 2, confirm in your reply the live task-definition revisions** (the PM names them in the go note; see "Placeholders"). You cannot read ECS, so say what you can and cannot see.
4. **After the one run, report** the numbers listed in Part 2 (run id, image line, the collector's one LegiScan report line, counts) and then **stop**. I verify on the Mac and post a `reply-verified-` note; do not start a second run until it exists.

## What this does and why
Illinois's first scrape (run `il-2f5c0b6e44ac`, your report `8c3bb7e`, verified on the Mac in ddp-sync `db15f6c`) stored bills and vote COUNTS from ILGA's file repository, with **no voter names** (0 person votes), because no LegiScan key was mapped. Ramon decided on 12-08 that Illinois does not go live until the LegiScan vote loader is built and deployed. The loader is merged (openstates-scrapers #500, ddp-open-states #676 and #681); the key is in Secrets Manager (Ramon, 12-10); the terms question D1 is answered (12-10); the execution role may read the secret (your `4261259d`: the role is allowed on the exact secret, so no role change). What is missing is the key on the collection task and ONE run that uses it. This request is that run. Names are attached only to vote events ILGA already gave as counts; no vote event is created from LegiScan alone (plan decision D2). Illinois stays `scraping`, not live: no routing, no LegBot, no Voatz, no scorecards.

## What the "settings update" is (read from the manifest, the collector and the deploy script)
**Finding, said plainly: no manifest value is missing, and no manifest PR is needed.** On ddp-open-states `origin/main` the `il` entry already has `votes.named_votes_source: legiscan` (merged with OPEN-1421; the host manifest already carried it when your 12-10 trial of the advance changed exactly five values, all other `il` values unchanged) and the five advance values you applied at `7ff942c7`: `status: scraping`, `archive.enabled`, `enrollment.cloud_path`, `enrollment.people_refresh`, `scrape.load_on_fargate` all true; `replica_routing` and `legbot_replica` false; no timing entry. The collector reads `named_votes_source` from the manifest copy **baked into the scrapers image** (`cloud_collector.py` `named_votes_source()`; the Dockerfile copies `jurisdictions.yaml` and the validator), so the manifest part of the settings travels with the image the PM builds. The one stale item is a comment line in the `il` block ("it stays probing, no cloud_path"); it is text, not a setting, and nothing reads it. I do not propose a PR for it.

So the settings update is, in order:
* **S1 (the task definition setting, made by the PM-built key image, not by you):** `deploy-scrapers-image.sh` run with `ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY=VA_API_KEY`. Meaning (from the script's header, PRIMITIVES.md and RUNBOOK): it adds one new `secrets` entry named `LEGISCAN_API_KEY` to the shared `ddp-scrapers` family only when no entry of that name exists. Its value is built from the family's existing `VA_API_KEY` entry: the same secret (`ddp-scrapers/legislature-api-keys`, which holds all five keys plus `LEGISCAN_API_KEY`, your `49a4db2`), with `LEGISCAN_API_KEY` as the JSON key. The `-ca` family is copied from the new `ddp-scrapers` revision, so it carries it too; `ddp-scrapers-db` is untouched (it needs no LegiScan key: the fetch runs in the collection task). Run again with the same value it says "already present"; with another value it stops. It never prints the value. This follows Ramon's 12-10 decision "shared main family" (there is no Illinois-only family). Consequence you should know: every state's collection task on `ddp-scrapers` gets the variable in its container (OPEN-639); the collector removes it from the scraper's own environment, and only a state whose manifest says `named_votes_source: legiscan` (only `il`) uses it.
* **S2 (host, read-only for you):** confirm the host manifest has `il.votes.named_votes_source: legiscan` and `il.status: scraping` (read it back; print those two values only). **No manifest rollout is part of this request.** If the host's `il` block lacks the value, stop and report: do not pull or roll anything on your own (a manifest rollout is its own go).

## Placeholders (the PM fills these in the go note; I do not know them)
* Key image tag and registered revisions: **`<ddp-scrapers:REV / -db:REV / -ca:REV>`** (the PM names them at build time; the key image is built right before Ramon's go).
* Commits the image carries: **`scrapers=<commit>  core=<commit>`** and the ddp-open-states commit its manifest copy came from: **`<open-states commit>`** (it must contain `7ff942c7` and the `named_votes_source` line).
* Exact go wording and its note id.
* The Illinois run's start window (see Part 0).
* **Image-line stop condition (yours):** the first `scraper image:` line of the run must show exactly the `scrapers=` and `core=` commits the go note names, and the Fargate task must have the LegiScan key environment variable present. **Prod checks only that the NAME `LEGISCAN_API_KEY` exists in the task definition's `secrets` list and in the run's task (names only), never the value.** If the commits differ, or the name is absent, **stop, do not trigger, report.** (Reminder from your own notes: the 12-10 first scrape ran on v168; its image line was `scrapers=3e1b6a20 core=d8719e90`. A different line is expected and correct now.)

## Part 0 (read-only gates before any write)
G1. Go note present, quoting Ramon's own words naming Illinois; the code, revisions and window in it.
G2. Restore point: record "now" as the restore point (you cannot read the RDS time); record the host manifest commit and md5 (rollback reference).
G3. Nothing in flight: ddp-sync `/status` shows no run for `il`, and **no ddp-sync job, scrape, archive or load in the last 10 to 12 minutes** (one run per state at a time; a manual trigger while one is going answers 409). Other states' jobs may run (Fargate runs in parallel); say which.
G4. Window: **not Sunday from 02:00 UTC and not inside the hours after any nightly state's start in `openstates_scrape.timing`** (read it; I have not). The first Illinois scrape took about 4.5 hours to load (collection done about 2 h, load 8,477 s) plus the archive, so start early enough to end before Sunday 02:00 UTC (the next Sunday is 2026-12-13) or ask the PM for another window. Not verified: whether the second run takes the same time (the load is a full re-load of the 104th).
G5. S1 and S2 above are in place (names only). The key-image revisions in the task definition are the ones the go note names.
G6. Baselines (production, read-only SQL, the same ones as your 12-10 report; **report the numbers before the trigger**):
```
-- Illinois (jurisdiction name 'Illinois'), by joining through legislative sessions
select count(*) from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id where j.name = 'Illinois';
select count(*) from opencivicdata_bill b join opencivicdata_legislativesession s on s.id = b.legislative_session_id join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id where j.name = 'Illinois' and s.identifier = '104th';
select count(*) from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id = ve.legislative_session_id join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id where j.name = 'Illinois';
select count(*) from opencivicdata_personvote pv join opencivicdata_voteevent ve on ve.id = pv.vote_event_id join opencivicdata_legislativesession s on s.id = ve.legislative_session_id join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id where j.name = 'Illinois';
```
**Mac baselines I measured on the replica now (2026-12-10 23:17 UTC):** session rows **19**; bills in the 104th **12,438**; vote events **2,882** (all with counts); **person votes 0**; sponsorships 45,839 (44,580 with a person); people with memberships (legislature and governor) 529. These equal your 12-10 production numbers. Your production numbers at G6 should match; if they differ, say so and stop.

## Part 1 (read-only): the settings, as above
S2 read back and the names check of S1 (the task-definition secrets list names; the run's task names). Nothing written by you.

## Part 2 (HOLDS for its own go words): ONE Illinois run on the key image, with the LegiScan fetch inside it
**Trigger (the exact form your own 12-10 Illinois run used, `18dc20b`; the route is `POST /trigger/openstates-scrape/{target}` in ddp-sync's `triggers.py`; ONE trigger):** `.../openstates-scrape/il` with **no session argument**, as on 12-10 (the same call that loaded the 104th). The LegiScan fetch is not a separate command: `cloud_collector.py` runs it inside the Illinois collection task just before the scrape when the manifest says `named_votes_source: legiscan` (PRIMITIVES.md "`legiscan_dataset.py`", RUNBOOK "LegiScan named votes"). There is no manual loader command on the host and none is authorized. Do not pass a session argument unless the go note names one (I have not verified how a session argument would be read for Illinois's one current regular session).

**What the fetch does (from the code, not invented):** at most **2 LegiScan calls per run**, enforced in the client: `getDatasetList` for state IL (reads the current regular-session dataset's hash and access key), then `getDataset` once, only if the hash differs from the kept one (none is kept yet, so expect a download). It never makes per-bill or per-roll-call calls. The zip is kept in the collection bucket under the state's `_cache` folder; the scrape is handed its path together with a checkout of the public people repository (both or neither). The client name is `DDP-open-states-legiscan/1.0 (Digital Democracy Project)`. The key and the dataset access key are held in memory only and never go in a log line, file or report.

**Budget (quoted from the plan, not measured on the key):** the free LegiScan Public API allows **10,000 queries a month** (LegiScan's API page, read 2026-12-08); our key's level is not known and what happens at the limit is not stated. Illinois weekly is about 9 calls a month (0.1%); this one run is at most 2 calls. Ramon approved "LegiScan credit OK" on 12-09 (as relayed in the notes). A key that is invalid or over quota is a stop condition below.

**The report line to read (task log of the collection task, `LegiScan named votes (il): ...`):** `downloaded` or `unchanged`, dataset dated YYYY-MM-DD, `N calls made` (N must be 2 or less); or `fetch failed (LegiScan answered HTTP 403 to getDatasetList); ... scraping WITHOUT voter names (counts only)`; or `the people files could not be fetched (<ExceptionClass>); scraping WITHOUT voter names (counts only)`. **Read this line yourself and quote it; on 12-10 neither side could find the equivalent line, and that gap must not repeat.** Read the whole collection task log's end and the stderr report, not a window around the start.

**STOP RULES (stop, report the exact lines, no retry, no second run):**
* any HTTP **403 or 429** from ILGA's repository (the earlier "Illinois stops on any 403/429" rule of `18dc20b` stands) or from LegiScan;
* any LegiScan error: invalid key, over quota, a 4xx or 5xx from LegiScan, or the report line saying `fetch failed`: **do not retry, do not trigger again** (the scrape itself continues counts-only; let it finish and report; do not stop the task unless the go note says so);
* a timeout, a missing file, or the run's own log not naming the 104th General Assembly;
* the image line not matching the go note, or the LegiScan key name absent from the task;
* more than 2 LegiScan calls reported, or **any line that contains a key or a dataset access key (stop at once and tell me; never copy it into a note)**;
* any other state's data changing, or the bill count falling below 12,438.
**Never print or write any key value, anywhere.** Lines you quote must be fixed wording only; if a log line carries a URL with a query string, cut the query string.

**Expected results (what I expect, not measured; the plan's first real measurement is exactly this run):**
* the bills in the 104th stay **12,438** (or rise by the few the legislature added since); sessions stay 19; vote events stay **about 2,882** (D2: none is created from LegiScan alone; a rise means new ILGA votes since 12-10, not LegiScan);
* **person votes rise from 0 to above 0**: names attached only to events ILGA gave as counts whose LegiScan roll call matches on date, chamber and counts (PLAN section 3); events with no match, ambiguous matches or differing counts stay counts-only. **I have no measured match rate; a low rate is a finding for the PLAN, not a failure of the run.** Not verified: how many of the 2,882 events have a LegiScan roll call.
* every event that gets names has a voter list that adds up to its yes and no counts (checked by me on the Mac);
* a line in the run's report for unmatched or ambiguous roll calls, as the loader prints them (not verified how detailed).
**Open unknown the run answers (PLAN section 7, must be read, not assumed):** whether openstates-core's import **replaces** a stored event's voters when the event is re-emitted. This is the first time Illinois events are re-emitted, so tell me the counts of person votes before and after and whether the number of voters per event equals its counts; I read the rest on the Mac. If core merges or keeps old voters, the design goes back to Ramon.

**After the load, report (and stop):** run id; the image line; the task definition revisions used (collection `ddp-scrapers:REV`, load `ddp-scrapers-db:REV`); duration; the LegiScan report line (quoted); counts for sessions, 104th bills, vote events, person votes, versions (the same SQL as G6, after); any error lines (fixed wording only); the archive's closing line when it ends. Voatz stays off.

## What I check on the Mac afterwards (my part, read-only)
Replica counts (sessions, bills, vote events, person votes) against your numbers; events with names versus events without; per event, the voter list against its yes, no and other counts; no event with two sets of names; the same sample bill read twice for replace-versus-merge; unmatched voter names (the existing unmatched-voter check); `quality_check.py --structural il` (people, versions, attribution gates); one bill page and one API or broker answer that returns a named voter list, to confirm the LegiScan source link and the credit line (CC BY 4.0, NEXT-369) appear; govbot check is not run. Then a `reply-verified-` note. Not verified now: that the credit line is deployed anywhere (NEXT-369 is a go-live gate, not part of this run).

## Rollback
The settings: **set back nothing by hand.** S1's new secrets entry stays on the registered revisions (undoing a registration is a deregister and needs Ramon's own go in the prod session; an unused entry is harmless: no other state reads it). The data: delete nothing. The next Illinois run rebuilds each event from ILGA's files and attaches names from the newest dataset on hand (stateless, PLAN section 7), so names cannot be removed by a settings change alone; whether a later counts-only run clears them depends on the core question above. If the run goes wrong, the restore point from G2 is the reference and the decision to use it is Ramon's.

## Not authorized
Any other state; `all`; a second Illinois run or any retry; any session argument not named in the go note; any LegiScan call outside this run (no manual fetch, no per-bill call); the people load or refresh (the held people draft OPEN-1409 stays unmerged and unloaded; I know names may match worse until it is loaded); a manifest rollout or pull; a recompute; LegBot; `replica_routing`, `legbot_replica` or `status: live`; session rows; `onboard_jurisdiction` real run; a ddp-sync restart; a timing entry or schedule line; a deregister of any revision; printing, copying or writing any secret value, key or dataset access key; anything beyond the go's words.

## The go wording (the PM brings it to Ramon; I do not write a go)
"Run the Illinois settings update and ONE LegiScan named-votes fetch on the key image as in the note; stop at the first error."
The go note must quote his words naming Illinois and give: the key-image revisions, the `scrapers=`, `core=` and open-states commits, and the window.

## Still blocking Illinois going live after this (none is a step of this request)
The vote loader's first real result read (this run), the people draft (OPEN-1409) merged and loaded, Illinois's own scorecard config (BROKER-735 line 2) measured on 20+ real bills, the broker release with migration 0159 (BROKER-739), the credit line on the website (NEXT-369), and Ramon's own go for each.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
