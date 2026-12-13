# Request (NOT A GO): one download of California's 2019-20 bulk data file, to read the real wording of a conference-report vote (OPEN-1680)

Status: **NOT A GO.** Nothing here runs until Ramon gives his OWN words (the project manager cannot approve it). This is read-only: one file is downloaded and read on a Mac session; nothing is written to the database, nothing is published, no scrape runs.

## What I need from you
(You, the person reading, are Ramon.) One decision, in your own words:

1. **May a Mac session download ONE file, the legislature's own yearly bulk data file for the 2019-20 session, once?** It is a data file (a zip of tables), not a web page. Total requests: **2** (one size read, then one download).
   Suggested words if you agree: *"Yes, one download of the California 2019-20 bulk file, size read first, stop at any refusal."*
2. If you say no, OPEN-1680 closes as "not present in the data we can read": the conference-report label is then built without a real California example.

## Why this file, and why not the web page
* The California scraper does **not** read the legislature's web pages. It reads the legislature's bulk data: `scrapers/ca/download.py` fetches `https://downloads.leginfo.legislature.ca.gov/` + `pubinfo_<year>.zip` (the `--year` option; session `2019-2020` uses `pubinfo_2019.zip`) and loads these tables: `BILL_MOTION_TBL` (the motion wording), `BILL_SUMMARY_VOTE_TBL` (one row per roll call: bill, house, date, motion id, ayes, noes, abstain, result), `BILL_DETAIL_VOTE_TBL` (each member's vote), `BILL_HISTORY_TBL` (the action lines). So the file is exactly what the scraper would read.
* The page route is closed to scripts: the votes page answered a "Just a moment" challenge (HTTP 403) on the one read the prod agent tried (note f0dae6e4; your approved six reads: note bfde4e74). The bulk-data host is a different thing and answers scripts: the same server answered the prod task `200 OK` for the loader kit on 11-30, and the 12-12 download below got `200`.
* Why this session: no saved material has a California conference-report vote. The prod agent chose AB 74, the Budget Act of 2019 (`201920200AB74`), which reportedly had both houses act on the conference report on 06/13/19 (Senate 29-11, Assembly 60-17). **That is a search summary, not verified.**

## How the 2025-26 file was fetched (the precedent to copy)
* A Mac session (the helper of the State Specific Handling session), on **2026-12-12**, from the Mac, not the prod agent. It saved `pubinfo_2025.zip` in a work folder outside every repo (folder for OPEN-1623's work; the saved response headers show **HTTP/2 200, `content-length: 1292419663`** bytes = **1.29 GB (1.20 GiB)**, `last-modified` 2026-11-30, header read at 18:21 UTC, file complete about 10 minutes later). Nothing was loaded into any database from it; the tables were read in place with a small read-only script.
* The URL form (public data site, no key, no login): `https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip`. The 2019-20 file would be `https://downloads.leginfo.legislature.ca.gov/pubinfo_2019.zip`.
* The earlier Fargate trial (11-30) downloaded the then-current daily file: about 1.1 GB, one request, about 10 minutes including the database load.
* The saved file is mode 644. The new one is to be mode 600.

## SIZE: an estimate, not a reading
* I cannot read the listing live (no live requests from me). **Estimate for `pubinfo_2019.zip`: about 1.0 to 1.3 GB, point estimate 1.2 GB.** Basis: the 2025-26 file is 1.29 GB; a 2019-20 session has the same kind of tables and a similar number of bills, but I have not seen it. **This is a guess from one other year.** The yearly files are final once a session closes, so it should not change after the first read.
* **STEP 1: read the size first (1 request).** The requester sends ONE `HEAD` request to the URL above (or reads that one line of the listing) and reads `content-length` and the status line. **STOP, and download nothing, if** the status is not 200, the answer is not a zip, or the size is **larger than 2 GB** (the smaller of 2 x the estimate = 2.4 GB and a 2 GB cap). Note for Ramon: the brief's rule "1 GB or 2x, whichever is smaller" would stop at the expected size itself, because the 2025-26 file is already 1.29 GB; I used 2 GB for that reason. If you prefer a lower cap, say the number.
* **STEP 2: download ONCE (1 request).** `GET`, no retry, no resume loop (no `-C`, no wget `-c`, no retry flags), a size guard on the client (`--max-filesize 2147483648`), a time cap of 30 minutes. If it stops part-way, it stays stopped and the partial file is reported, not resumed.
* **Total: 2 requests**, to the one URL.

## Who runs it, and where it goes
* **A Mac session**, the same kind that did the 12-12 download (not the prod agent: the file is for reading on the Mac, no production host is involved).
* Saved in a new, empty folder **outside every repo** (a scratch folder), file mode **600**. Nothing goes to the database, nothing is published, no scrape, nothing is committed.

## What I will search for (read-only, on the saved file)
Unzip only these tables from the saved file (a local read, no request): `BILL_MOTION_TBL`, `BILL_SUMMARY_VOTE_TBL`, `BILL_HISTORY_TBL`, `LOCATION_CODE_TBL`, `BILL_TBL`.
1. **AB 74, bill id `201920200AB74`, 06/13/19:** every summary-vote row for it, with the motion text **verbatim**, the house (location code), the date, the tally (ayes, noes, abstain) and the result, plus the history lines for the conference report on those days.
2. **Any other conference-report votes in the file:** the count of vote rows whose motion text names a conference report (and the same by house), with **2 examples** quoted verbatim (bill, house, date, motion text, tally).
3. Nothing else is read out. I delete nothing: the file stays where it is, outside the repos, for the label build.

## STOP RULE
Any **403, 429, 400, captcha, "Just a moment" or other challenge**, or any answer that is not a data file (an HTML page), **ends it**. No retry, no second request, no other address. Report the one status line (and nothing from the body). A HEAD refused while a GET would work is not a reason to try the GET: the 11-30 Fargate trial saw one HEAD 403 with a GET 200 from the same server; here a refused HEAD ends it anyway.

## What it decides
With the real wording, the `ca`-block label for **both adopted and refused conference reports** (your 12-13 "Yes, count them") is built from it (OPEN-1680). Without a conference vote in the file, OPEN-1680 closes as "not present in the data". It does not change production.

## Not authorized
Any other file or year; a second download; a retry or resume; any page read on the legislature's site; any scrape; any database load; any production step; the daily files; `all`; anything outside the one size read and one download.

## What I did not verify
* That `pubinfo_2019.zip` exists under that name and holds session 2019-20 (I have not read the listing; the 2025-26 file naming is the only evidence).
* The size (estimate only), and whether the legislature's host will answer a HEAD.
* That AB 74 had a conference-report vote on 06/13/19, and the tallies (search summary only).
* That the 12-12 download was done with a plain `curl` or `wget` and no special headers (the command was not saved; only its response headers were).

Tickets: OPEN-1680 (this), OPEN-1066, OPEN-1623 (the 12-12 work).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
