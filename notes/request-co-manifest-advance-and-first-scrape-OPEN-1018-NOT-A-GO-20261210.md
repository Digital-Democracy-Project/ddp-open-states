# REQUEST (NOT A GO; both parts hold for Ramon's own go naming Colorado): Colorado manifest advance, then ONE first scrape. Steps 2 and 3 of 3 for Colorado (step 1, the people load, is pre-approved: `42cf03be`). OPEN-1018 (epic OPEN-146). 2026-12-10, Broker Assistant session

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Colorado and the part. Part 0 is read-only and needs no go. The shape follows the New Hampshire and New Jersey requests (verified, 2026-12-10).

## What I need from you
1. **Part 0, read-only, now:** the reads below (paste the lines).
2. **Part M, only under a go naming Colorado and "Part M" and the merge commit:** the settings pull at that exact commit (trial first, then once).
3. **Part S, only under a go naming Colorado and "Part S", and only AFTER Part M is done and read back AND the image gate below passes:** ONE whole-session first scrape, once, no retry.
4. **After each part: one report note, then wait for my `reply-verified`.**

## Order, and what must exist first (MEASURED by me today)
1. **People load first** (pre-approved, `42cf03be`: trial, then save if 364 created and 0 errors, people `123406697ed9`). I verify it on the Mac before Part M.
2. **The manifest PR exists but is a HELD DRAFT:** ddp-open-states **#708**, head `1b3b67c3`, one commit under a neutral author, `jurisdictions.yaml` **5 added / 5 removed in the `co:` block** (`status` probing to scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` false to true). It must be taken out of draft and merged by Review Tickets first; **the go names the merge commit** (I post it as a short update when it exists). Validator OK (52), six manifest suites 450 passed.
3. **The image must carry the corrected session dates BEFORE the first scrape.** Merged today (Review Tickets): openstates-scrapers **#535 = `960e8a8b`** (OPEN-1177: 2021A, 2023B, 2024B, 2025B dates read from the legislature's own Senate journals; the stored session rows change only when a scrape on such an image runs). **The image in force is v169 (`ddp-scrapers:166`, scrapers `782803d`, core `62698277`, PM note `232951a1`), which does NOT contain #535.** The PM builds images: a v170 with scrapers `main` at or after `960e8a8b` (and core `62698277` or later) is the precondition. The go for Part S names that image.

## Part S: the scrape (exact)
* `POST /ddp-sync/v1/trigger/openstates-scrape/co?sessions=2026A` : one call, no `full=true`, **no `skip_people_check`**, no other argument, **no retry**. Colorado's scraper takes no `start=` (`scrape.start_filter`): every run walks the whole session, backward. `2026A` is the one active session until 2027-01-11 (`SESSION_2027_STARTED` then turns 2026A off and 2027A on, scrapers #510); naming it stops a later flip from changing what this run reads.
* **Expect a long run:** the probe took about 28.5 s a bill; govbot counted 714 bills for 2026, so about 5.7 hours, with a 12-hour risk; the manifest timeout is 16 hours (OPEN-1178). Start on a weekday between 13:00 and 16:00 UTC (it will run across the night windows, which is fine for other states: per-state locks, different sites). Stall check only, no hard scrape limit (the owner's rule for first scrapes, OPEN-477).
* **Gates (stop if any fails):** (1) people loaded and read back (`reply-verified-co-people-load`); (2) manifest rolled out (`co` is `status: scraping`, `cloud_path`, `archive.enabled`, `people_refresh` true on the host; a 404 "Unknown target" means not); (3) **image proven:** name the active `ddp-scrapers` revision and its scrapers commit and prove `git merge-base --is-ancestor` for each of `7128782e` (#350 motion rules), `27c910c07` (#363 session types), `dd792888` (#510 the 2027A entry) and **`960e8a8b` (#535 dates)** against it; the first scraper-image line of the task must show scrapers `960e8a8b` or later and core `62698277` or later, else STOP and report; (4) no Colorado run in flight (a 409 = stop, never `skip_people_check`); (5) outside the windows (UTC): not Sunday from 02:00, not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 slot; (6) `legbot_replica` is false (no LegBot hand-off expected or authorized); (7) a restore point first (the latest restorable time is not readable by you: record "now").
* **Stop and report (no retry, no rollback) on:** a failed task, any HTTP 403/406/429 from the legislature's site, zero bills, a session-list error, or numbers outside what I expect below. Removing the stored data is a separate go.

## What I expect (so the report can be read against it)
Colorado's 2026A bill list is about 700 bills; the vote events about twelve times the bills sampled by the probe (368 vote events on 30 bills); every bill version is a PDF (the PDF reader, core `62698277`, removes struck-out law). The five corrected session rows (2020B, 2021A, 2023B, 2024B, 2025B) carry the OPEN-1177 dates after the scrape. I do not promise numbers I have not measured: the report's first lines (bills, versions, vote events, session rows, duration, the scraper-image line) are the baseline.

## Part 0. Read-only reads (now; paste the lines)
```sql
-- 0a. Colorado people and bills (Mac replica 2026-12-10: 0 and 0 before the people load).
SELECT count(DISTINCT p.id) FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Colorado';
-- 0b. Colorado sessions and bills with their dates (the five to be corrected carry the OLD dates until the scrape).
SELECT s.identifier, s.start_date, s.end_date, count(b.id) FROM opencivicdata_legislativesession s
  JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE j.name = 'Colorado' GROUP BY 1,2,3 ORDER BY 1;
```
Also paste: the host manifest's md5 and `git rev-parse HEAD` of the production manifest checkout; whether any ddp-sync job or Colorado run is going now.

## What I check on the Mac side afterwards
After Part M: the host manifest md5 equals `jurisdictions.yaml` at the commit named; the `co:` block shows the five values. After Part S (when the replica catches up): bills, versions, vote events and session rows (the five dates) equal your report; `quality_check.py --structural co` (limits: 4.7% unresolved voter names, 5.5% versions with no stage); the govbot data check; `validate_bill_stages`; the PDF text (struck-out law removed, noise measured over every comparison); other states unchanged. Then `reply-verified-co-...`.

## Not authorized
Any other state, `all`, a refresh, a retry or second run, `full=true`, `skip_people_check`, a LegBot run, a recompute, a restart, switching Colorado live, `replica_routing`, the 2027A session, any value or secret in a reply. Voatz stays off. Colorado has no Voatz organization.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
