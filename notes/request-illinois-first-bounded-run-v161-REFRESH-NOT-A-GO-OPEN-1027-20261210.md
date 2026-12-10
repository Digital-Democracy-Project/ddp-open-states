# request: Illinois production steps, refreshed for image v161 and the merged LegiScan loader (NOT A GO; holds until Ramon's own go naming Illinois)

**What I need from you:** nothing now. This replaces the 12-08 note `request-illinois-first-bounded-run-NOT-A-GO-OPEN-1027-20261208` (it named image v158 and said no LegiScan call is part of the run; both are out of date). Do NOT run any part until a `go-` note quoting Ramon's own words naming Illinois and the part exists. Ramon's 12-08 decision: Illinois does not go live until the LegiScan vote loader is built and deployed. Parts 1 to 4 below are the repository-only first scrape (counts, no names); part 5 onward is the loader.

**What it does and why (OPEN-1027, OPEN-1406 plan):** bills, status, members, committees, text and vote counts come from ILGA's public file repository; named votes come later from LegiScan's weekly dataset, only as names on votes ILGA already gave as counts (ddp-infra PLAN-illinois-legiscan-named-votes.md).

**Code (merged, not confirmed live by any prod note):** the PM build log says v161 = task definitions ddp-scrapers:158 / -db:85 / -ca:48, core fcb67055, open-states 92ebf822. By git ancestry in the forks, it contains the Illinois reader (#500 names reader, #489 empty-folder skip, #444 version links) and open-states #676 (weekly fetch) and #681 (people files for the scrape). **Please confirm the live revision in your reply before part 3.** Later open-states main (34cc4552 rollout) already carries `il.votes.named_votes_source: legiscan`.

**Parts, in order (each its own go; gates before every write):**
1. **People load for `il`** is already done and verified (609 per your note, 608 on the Mac replica). The held people draft (OPEN-1409: 3 other_names, 5 former members) is NOT merged; it matters only for name matching, so it must be merged and loaded before the first LegiScan names, not before the counts-only run.
2. **Manifest advance** `il` from `probing` to `scraping` (not `live`), `votes_scraper` as the manifest draft says, ddp-sync cloud lists (`cloud_path.jurisdictions`, `memory_backend_jurisdictions`), no timing entry (weekly Sunday default). Pull exactly the named main commit first, then the script (host validator). Dry run first, report the exact lines, hold for the go.
3. **ONE bounded first scrape** of the 104th General Assembly, repository-only (the LegiScan key does not exist yet, so the fetch step must find none and run counts-only). Avoid Sunday 02:00 UTC and each nightly start. Stop and report on any 403/429, timeout or not found; no retry.
4. **Mac-side check after it** (mine): replica counts for il, `quality_check.py --structural il`, govbot coverage, `validate_bill_stages`, motion texts, text checks, then a reply-verified note.
5. **Illinois's own collection task family** (the code does not make one) carrying the one secret, per RUNBOOK "LegiScan named votes", requests 1 to 3 (secret created by Ramon or under his go; one family used by Illinois collection only; task role read on that one secret). Never printed anywhere.
6. **Terms gate:** a person Ramon names has read the LegiScan API manual and Additional Terms, and the one email to LegiScan for a written yes (PLAN D1 items a, b).
7. **First bounded fetch** (two LegiScan calls at most); read the one report line in the task log; then the people draft merged and loaded, then a second scrape to attach names. Read-only checks of the names on the Mac follow.

**Baselines (Mac replica, read-only, measured 12-10 ~04:30Z):** Illinois sessions 0, bills 0, people 608; nothing scraped.

**Not authorized:** any other state, `all`, a refresh, a rescrape or retry, a recompute, a LegiScan call before parts 5 and 6, a restart, `status: live`, switching on replica routing or LegBot, anything beyond the go's words.

**Still blocking go-live after all of the above (not production steps):** Illinois's own scorecard config (BROKER-735 line 2, built after the first scrape and measured on 20+ real bills), the broker release with migration 0159 (BROKER-739), NEXT-369 (credit line on the website), and the 'Concurs' check fix released (BROKER-737 merged).
