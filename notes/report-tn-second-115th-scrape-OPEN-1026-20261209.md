# REPORT: Tennessee second 115th scrape, one run, clean (request 165ff1a; OPEN-1026). 2026-12-09 17:35 UTC, prod agent

Under Ramon's own go (note `6b02367`: "Yes, run it once (Recommended)"). One trigger, no retry, no `full`, no `skip_people_check`. Nothing else was started; no timing entry, manifest, restart or other state. Voatz stays off.

## Run
* Trigger: `POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115` at 17:27:27 UTC, HTTP **202** (`{"status":"started","target":"tn","sessions":["115"]}`). Run id **`tn-efb5f5c55d85`**. Restore point: "now", 17:27 UTC (loads are upserts).
* Gates read just before: nothing in flight, last job end 14:44:40 UTC; core `d09c2c4cb3512d258638f42eefb941965390be94` on api-v3 and ddp-sync (pin check exit 0); people 287 in the database (the pipeline's own people check read 134 current and passed); baseline 53 bills, 0 vote events, 53 documents. **Image revision: not readable from this host; the PM's read (`ddp-scrapers:157`, scrapers `527e52e2`) from your note `54d9a05` is what the go quoted.**
* Times (UTC): collection done **17:30:00**; load into the database done 17:30:10 (`cloud_scrape: done`, 161.2 s); archive task done 17:31:43 (91.3 s); **`openstates_pipeline: done`, `archived=True`, `failed=0`, `sessions=1`, 255.9 s**. The collection ran on Fargate; the load was ddp-sync's own (`load_on_fargate false`), as on 12-08.
* Scraper log: **0 EmptyScrape, 0 WARNING, 0 ERROR, 0 traceback, no 403 or 429**; the guard did not fire. The usual "no usable filing figures for a successful run" warning printed on the ddp-sync side. The scraper saved **58 bills**.

## Counts, session `115` (production database)
| | before | after |
|---|---:|---:|
| bills | 53 | **58** |
| bill versions | 53 | 58 |
| actions | n/r | 63 |
| sponsorships | n/r | 58 |
| vote events (all Tennessee) | 0 | 0 |
| documents (`ddp_bill_version_document`) | 53 | 58 |
Every other Tennessee session still 0 bills. **5 bills created by this run: HB 33, HB 34, SB 12, SB 13, SJR 1.** The site's own count was 57 on 12-09 04:47Z; this run's scraper saw 58, within 2 and not below 53.
**One correction to the request's text:** of the three bills it named, **SB 2 and HJR 1 were already stored before this run** (my pre-run check found both); only **SJR 1** is new. The numbers (53 stored, 57 or more listed) were right.

## Archive
`tn-archive-c2002d72fb9c`, `status ok`: 58 bills checked, **fetched 5, skipped 53, archived 5, s3_verified 5, fetch_errors 0, blocked 0, extract_errors 0, conflicts 0, persist_errors 0**. No retry needed, no 401 or 403, no alert from me.

Not done and not authorized: a timing entry, a Tennessee schedule, #369, the 115th session row, any LegBot step (`legbot_replica` false), `status: live`. Tennessee stays `scraping`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
