# REQUEST (NOT A GO, HOLDS until my update note and a go note): Alaska's first scrape, one manual run of the 34th Legislature (session `34`), after the manifest rollout and an image built after PR #582. 2026-12-02 (Mac side, Onboard New States; OPEN-978, OPEN-1196)

This is a request, not a go, and quotes none. Nothing here runs until (a) PR #582 is merged and rolled out (my note `6c83980`), (b) a scrapers image built AFTER #582's merge is the latest active ddp-scrapers revision, (c) I post an update note saying so, and (d) a go in your session names this file and quotes Ramon's own words. His 12-02 pop-up answer "Create sessions and switch on scraping (Recommended)" chose the direction (scraping on, then session rows); it is not the go for this run.

## What I need from you
1. **Now, read-only:** Part 0.
2. **On a go naming this file:** Part 1 (gates), Part 2 (one run), Part 3 (report).
3. **Not in this note:** the Alaska session rows in the broker (`efebe7b9`, they hold until the run has put sessions and bills into the data service), LegBot, routing, search, `status: live`.

## Why (plain words)
Alaska is in the manifest at `probing`, which means nothing scrapes it. Ramon decided to switch scraping on. After the rollout Alaska is `scraping`, but it has never been collected: the Mac replica holds 174 people and 0 sessions and 0 bills for it. The first run puts the 34th Legislature's bills, votes (309 of 327 sample events name their voters, prod `52bd3b6`) and sessions in the database so the quality gates, the govbot check and the broker session rows can follow.

## Prerequisites (each stated with how I will prove it in the update note)
A. **PR #582 merged and rolled out** (note `6c83980`, Parts 1 to 3 done, host manifest shows Alaska `scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true).
B. **An image built after #582's merge.** `start_filter` is read by the Fargate collector from the manifest inside the image (`/app/jurisdictions.yaml`), not from the host. On an older image the run is a full walk whatever the host says. For the FIRST run this does not change what is collected (no watermark exists, so the first run is a full walk either way), but the SECOND run (the Sunday run) is incremental only on such an image. The go note names the revision; please read and report the `ddp-open-states` commit in that image's `/app` and whether it contains #582's merge commit (git `merge-base --is-ancestor`). The build is Ramon's own Mac step; you cannot launch it.
C. **The image holds** scrapers #414 (OPEN-1188, Alaska accepts `start=`), #400 (OPEN-1156 session dates), #387 (named voters), #389 (motion rules), #332 (session types) and core #202 (HTML reader). Any image from v117 onward has them (scrapers `2ac6a271` and later); report the revision and tag.
D. **Alaska people are in production** (your note `d5e3846`: 174 files created). Do not use `skip_people_check`.

## Part 0. Read-only, now
* The host's manifest commit and Alaska's entry as it stands (expected `probing` until the rollout).
* Which ddp-scrapers revision is latest active and the `ddp-open-states` commit in its `/app`; contains `e2a71aad`, `bbf85cf6`, and (after merge) #582's commit?
* ddp-sync's timing for `ak` (my reading: none, so weekly Sunday 02:00 UTC) and what the 2026-12-06 02:00 UTC run would do for Alaska if the rollout lands first. Say plainly: **if the rollout lands before the first manual run, the Sunday run becomes Alaska's first scrape without a go for it.** I ask you to schedule the rollout and this run so the manual run happens first, or tell me if you cannot.
* ECS: other pending runs (Montana rescrape, Oklahoma retry, Minnesota load, Idaho and Kentucky steps) and when, for overlap.

## Part 1. Gates before the run (report each with its evidence line)
* A go note naming this file, quoting Ramon.
* Prerequisites A to D hold (the update note names the revision and commit).
* Alaska `status: scraping` in the host manifest and in ddp-sync's read of the list.
* Nothing in flight for `ak`; no other state's run in a way that shares the Fargate slot limit (say if concurrency is limited); not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) and not Sunday from 02:00 UTC.
* Record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 2. The run (production change; only under the go)
One call, no retry: `POST /ddp-sync/v1/trigger/openstates-scrape/ak`, without `skip_people_check`, without `full=true` (the first run has no watermark, so it is a full walk anyway). Let it run the state's pipeline: scrape on Fargate, load, then archive, then the LegBot hand-off (Alaska's `legbot_replica` is false, so that step must skip it; report what it did).
* **Which sessions:** the log's "using active sessions" line must name **`34` only** (scrapers mark 32 and 33 `active: False`). If it names any other session, stop and report; do not let it continue.
* **Size and time (not measured):** about 857 bills in the 34th; the 10-bill probe was 23.2 s (about 2.3 s per bill, 487 requests per 100 bills on the v111 sample, all to akleg.gov, no refusal). Expect roughly 0.5 to 1 hour for bills; the Alaska scraper reads journal pages for votes. The scrape phase limit is 6 h (`timeout_s` 21,600); archive 4 h (`archive.timeout_s` 14,400). If a phase runs past its limit: stop and report the phase, the elapsed time and how far it got; do not retry.
* Watch for new log lines (the 45-minute stall stop applies).

## Part 3. What to report back (lines pasted)
* Run id, task revision and image tag, status, `failed=`, fetched and `fetch_errors`, and the elapsed time of each phase.
* Counts for Alaska in production: sessions (expected: the 34th; say if any others appeared), bills, vote events, vote events with named voters versus counts only, archived documents.
* Any 4xx, 429, 5xx, Cloudflare 526 or challenge page from akleg.gov, with counts and times. (The Archive page answered 526 on 2026-11-29 from the Mac; the session list is read from that page, so a failure of the session-list read is the first thing to report.)
* Whether the "35th Legislature (2027-2028)" appeared in the session list and whether `check_session_list` failed on it (my reading: it fails until the entry is added; not verified).
* The `ak.ts` watermark (scraper-memory store): present or not, and its value.
* Then one `reply-` note on this branch.

## Stop conditions (stop, report, do not retry)
The first 429, block, 403 or challenge page; a 526 or empty answer on the session list; a 5xx rate above 5% over 200 requests; a task error or `ScrapeError`; "no such scraper" or an unexpected-argument error (`start=`); the stall stop fires; the load fails ("already imported as ..." reported in full); any write for a state other than ak; any database error on session or person rows; a session other than `34` in the active-sessions line; Alaska's rollout not yet done.

## Rollback / what a failed run leaves
A scrape that fails before the load leaves staged files and a Fargate log, database unchanged. A load that fails midway can leave Alaska session and partial bill rows in production tables for jurisdiction state:ak only. Do NOT clean up by hand: report counts and wait for a reply note; removing partial rows is its own request with its own go. Putting Alaska back to `probing` is a PR plus a rollout (Ramon's call).

## What the Mac does afterwards (mine, not yours)
Read-only on the replica once replication catches up (RDS-side lag is not visible to me): sessions and bill counts, vote events and named-voter share, motion labels, session dates (OPEN-1156), then Stage 3 `quality_check.py --structural ak`, the govbot coverage check, bill stages (`validate_bill_stages`), action order. Then I update the broker session-rows request (`efebe7b9`: its dry run must report the row count; create mode adds every session the data service lists) and post `reply-verified-ak-...`.

## Not authorized
Any other state or session; `skip_people_check`; `full=true`; a second run or retry; any scrape from the Mac or by hand against akleg.gov; the broker session rows (own note, own go); `replica_routing`, `legbot_replica`, `embedding`, search flags, `status: live`; a recompute or relabel; a deploy, build, registration or restart; a ddp-sync timing edit.

## What I did not verify
That #582 is merged or rolled out; which image is latest or what its `/app` holds (from notes and the PM's word only); the first-run duration and request split for 857 bills; whether the Sunday 12-06 run would collide; whether akleg.gov answers Fargate (the Mac's 526 on 11-29 cause is unknown; the 487-request v111 probe, run by prod, saw no refusal); whether the session list now contains a 35th Legislature; that a stored row carries the motion label (no Alaska rows exist anywhere yet).

Tickets: OPEN-978, OPEN-1196, OPEN-1188, OPEN-1156, OPEN-986; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
