# REQUEST (NOT A GO; Part 0 is read only, Parts 1 to 3 HOLD for Ramon's own go): New York run-now: pull the held manifest PR #691, ONE first full scrape on image v174, then (separately) a recompute (OPEN-1083, OPEN-1482, OPEN-1529, OPEN-1530). 2026-12-10, Website Upgrades session

**What I need from you:**
1. **Part 0 (read only, now):** answer the baselines below (counts only).
2. **Parts 1 to 3 HOLD** until a go note quoting Ramon's own words (the PM writes it; it names which parts). Per Ramon's rule this note has **no scheduled dates**: it is "run now when he says go". NOT A GO.

## Why
The New York people are loaded (553 created, your report `2f538e80`; Mac copy equal, `a108674e`). The first full scrape needs the manifest to say `scraping` with the cloud path and load switched on (held PR #691), and an image that carries the New York fixes. Image **v174** (PM note `6eb176d8`: `ddp-scrapers:171`, `ddp-scrapers-db:98`, `ddp-scrapers-ca:61`; core `9138282007c13c00449a3a7b4463890a842051ee`, scrapers `f08d50ed8fc508fc980c4ff6b39994b7bc3eab90`: FROM THE PM, not read from AWS by me) carries the New York version-stage rule (openstates-core #280, OPEN-1529: without it all New York versions have no stage and Stage 3's version gate would fail at 100%) and the Assembly "Mr. Speaker" reader (scrapers #540, OPEN-1530).

## Part 0 (read only): baselines (production)
Report counts only: New York bills 0 and sessions 0 (expected: never scraped); people with a membership 551 and memberships 602 (the Mac copy's numbers); New York jurisdiction rows 54; the host's manifest commit and md5; the running ddp-sync commit; **nothing in flight for New York and no ddp-sync job in the last 12 minutes**; the live revision of the three scraper task definitions (is v174 = 171 / 98 / 61 the latest?); the Fargate wait settings the host reads for `ny` today (shared 12 h alert, 45-minute stall stop).

## Part 1 (HOLDS): pull the held manifest PR #691
* **What:** pull exactly the main commit that contains the merged #691 (Review Tickets merges it; the go names the commit; the PR's last head was `62bcfc97`, CI `validate` green at my read). "Pull first, then the script" (OPEN-532). Trial first: a copy of exactly that commit, the new validator and the drift check, then the real pull and `sync-manifest.sh --check`. No restart.
* **The trial must show, by structure, exactly these New York values and nothing else of New York** (plus whatever other merged lines main carries since `02d07bf5`: if anything else differs, **stop and report**, do not pull): `ny` `status` probing to scraping; `scrape.timeout_s` 50400 to 64800 (read only by a local run); `scrape.fargate_max_wait_s` null to 86400 (an alert age, not a stop; PM-accepted); `scrape.probe_urls` gains `https://nyassembly.gov`; `scrape.load_on_fargate`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path` false to true; `votes.house_speaker_by_session` null to `'2025': Carl Heastie` (source: the Assembly's own site; inert until the image has scrapers #540, which v174 does).
* **Effect to know:** once `ny` is `scraping`, ddp-sync's weekly cycle includes New York from the next Sunday 02:00 UTC. If the first run is still going then, that scheduled trigger answers 409 and skips (no harm); a run that ends before it makes Sunday's an incremental run.

## Part 2 (HOLDS): ONE first full scrape on v174
* **Trigger:** `POST /ddp-sync/v1/trigger/openstates-scrape/ny` for the one active session, in the same form as Colorado's first scrape (`sessions=2025-2026`; no `full`; no `skip_people_check`; **no retry**). One call. The first-scrape people check will count the 551 people with a membership.
* **Image gate (stop before it does any harm):** the run's `scraper image:` line must name scrapers `f08d50ed...` or later and core `9138282...` or later (revision 171). Any other line: stop.
* **Expected (MEASURED on the v168 probe, 100 bills; ESTIMATE for the full run):** the Senate API session list shows **25,555 bills**; the scraper makes 2 requests per bill at the shared 60-requests-a-minute limit, so **about 14.2 hours** for the walk (0.499 bills per second), then the load on Fargate (minutes to an hour) and the archive after it. The probe made 201 requests, all HTTP 200, no 400, 403 or 429. Vote events: the sample had 103 events on 100 low-numbered bills (97 Senate, 6 Assembly): **do not extrapolate a number**, report the real one. Votes will be tagged by the New York motion block (floor and Assembly votes passage, committee votes committee-passage).
* **Limits:** no hard time limit (stall check 45 minutes; the alert age is 24 h after Part 1). Do not restart ddp-sync while it runs (a restart orphans the run; the restart today resumed six jobs, SYNC-255).
* **Windows (UTC):** not within 20 minutes of a nightly start (read the live timing file); a start that lets it end before the next Sunday 02:00 is cleanest but not required (see above).
* **Stop rules:** the first 400, 403 or 429 (the Senate API refused `full=true` with 400 on 2026-12-01; the fix is in the image, a 400 now means something new); a traceback or `ScrapeError`; a wrong image line; zero bills; a session-list error; **any real-looking key value in the log** (the log mask prints `<key>`; anything else: stop and tell, rotation is Ramon's call: he said no rotation on 12-10); the people check refusing. No automatic rollback.
* **"Done" means:** `openstates_pipeline: done` for `ny`, the scrape ok, the load finished (Fargate), the archive finished (status ok), the LegBot step stated (New York `legbot_replica` is false: none expected). Report the scraper's own counts (bills, vote events, versions), duration, any warning kinds.

## Does the first scrape need the api-v3 rebuild first? NO
api-v3 and ddp-sync on the EC2 host run core `016fd985` (no New York stage rule) until a later rebuild at `9138282` (a separate go). The **scrape, load and archive use the image (v174, core `9138282`)**, so they are unaffected. What api-v3 without the rule affects: the public API's version-stage display for New York bills until the rebuild (NOT VERIFIED beyond the code read: the post-archive hooks read the note's stage, OPEN-1519, which does not apply to New York's search/embedding flags, both off). The Mac's Stage 3 check uses core main and is unaffected.

## Part 3 (HOLDS, SEPARATE go): stored-data recompute after the scrape
`recompute-diff-order NY`, dry run first, on core `9138282` (prove the New York rule is present), `--commit` only on its own go after I verify the dry run. Not part of the go for Parts 1 and 2.

## What I check on the Mac afterwards (read only)
Bills, vote events, versions and documents against your report; NY people unchanged; Stage 3 (`--structural ny` on core main: attribution votes and sponsorships under 4.7%, version stage 0 unstaged, unique vote keys SKIP/NOT RUN: only the 6 Assembly events carry a key); gate J on the real data (the probe sample had 6 unresolved "Mr. Speaker" rows, 0 expected now); the govbot data check and bill stages (`validate_bill_stages`), the 2027-only LegBot rule; other states unchanged by per-state counts. Then a `reply-verified` (NOT A GO).

## Not authorized
Any part before a go note; a second run or a retry after a stop; `full`, `skip_people_check`; the recompute `--commit`; api-v3 or ddp-sync rebuilds; key rotation; any other state; a restart; `replica_routing`, `legbot_replica`, `status: live`; the knowledge-base flags.

Tickets: OPEN-1083, OPEN-1482, OPEN-1529, OPEN-1530 (OPEN-1458 key redaction). No secrets in this note.
