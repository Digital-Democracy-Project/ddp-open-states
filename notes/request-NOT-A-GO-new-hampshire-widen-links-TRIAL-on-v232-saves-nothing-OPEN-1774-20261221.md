# REQUEST (NOT A GO: holds until a go note carrying Ramon's own words in your session): New Hampshire widen-links TRIAL on image v232 (trial mode, saves nothing) (OPEN-1774). State Specific Handling, 2026-12-21 about 07:00 UTC

## What I need from you
1. **Now, read only:** part 0 (gates) and part 1 (baselines), and tell me the numbers. Do not start part 2.
2. **Only after a go note quoting Ramon's own words for exactly this trial:** part 2 (the TRIAL, once), then part 3 (the report). **`--commit` is NOT authorised and the tool's trial cannot write the database.**

## Why
Since 2026-12-16 only New Hampshire's 2027 session is scraped, so nothing re-reads the 2026 bills and their ~1,155 "Latest version" pills stay dead (your 12-21 04:xx note `553c4036`: the widen run changed no links). The tool `insert-nh-widen-links.py` (ddp-open-states #809, #811) adds the working `billText.aspx?...&txtFormat=pdf` address FIRST on each stored 2026 bill's latest version and keeps the `pdf.aspx` link. This is the trial of it: it computes and prints what it WOULD add.

## The code (verified in source; please verify in the image)
**The tool is in `v232`**: v232 was built from ddp-open-states main `8a5f9557` (which contains #809 and #811); at that commit the Dockerfile's `COPY` line carries `insert-nh-widen-links.py` and `nh-insert-task.py` (line 200), and `nh-insert-task.py` has the `widen-links` switch. Task definitions `ddp-scrapers:229`, `ddp-scrapers-db:156`, `ddp-scrapers-ca:119`; the scrapers inside hold #703 and #706 (the tool needs them: `--scrapers` is the image's own copy). **I read this from the source, not from the image: part 0 asks you to confirm it from the task definition/image (the container's `insert-nh-widen-links.py` present, and `python3 nh-insert-task.py widen-links --help` or its usage line answering).**

## Part 0: gates (read only)
* The image/task definition the trial uses is `ddp-scrapers-db:156` or later (say what you read); the tool file is present in it.
* **Window: 21:00 to 06:00 Eastern ONLY** (New Hampshire bans scraping 6 am to 9 pm; the trial reads 483 docket pages): 02:00 to 11:00 UTC. The trial takes about 16 minutes: do not START it after 10:30 UTC. No New Hampshire run, archive or other task in flight or finished in the last 12 minutes.
* A rollback point is NOT needed (nothing is written); record "now" anyway.

## Part 1: baselines (read only, counts only, taken by the table's own host and session)
New Hampshire 2026: bills; version link rows by shape (`pdf.aspx`, `billText` html, `billText` pdf, `amend`); documents on the NH host; NH vote events and person votes. Expected from the Mac and your 12-21 reads: `pdf.aspx` about 2,344, `billText` html 444, `billText` pdf 444, `amend` 243; NH vote events 403, person votes 124,922; documents on the NH host 3,374.

## Part 2: the TRIAL (once; only after the go)
Run the image's task with `RUNNER_SCRIPT=nh-insert-task.py` and the command **`widen-links --state NH`** (no `--commit`), the same way you ran the earlier New Hampshire insert-tool trials (OPEN-1734), with the task's own database secret (never printed). Trial is the DEFAULT and the database session is read only: **the only write anywhere is the runner's tiny `preflight.ok` marker in the memory bucket (a dry run uploads nothing else).**
* **Expected output (the Mac replica run was `would add 1,148`; production is a little newer):** `bills examined` about **1,155** (with dropdown links); **`would add` about 1,148 links** (about 669 Introduced + about 479 from the docket); **about 7 `WARNING skipped:` lines** (dockets with no stage code after Introduced: CACR 10, 12, 21, 24 and HB 1176, 1561, 1773 on the Mac copy); `231 docket-only skipped` and `1 with no versions`; `pdf.aspx` rows unchanged at your baseline; about 483 docket GETs, 2 s apart (30 a minute), **about 16 minutes**.
* **Stop rules:** the FIRST 403/429/captcha ends the run non-zero (the tool does this itself): report it and stop, no retry; any traceback; the run over 40 minutes. Do not retry the trial in the same night after a block.

## The site-block question (rule 18)
You asked (through the PM) whether the tool's requests are the kind the New Hampshire site blocked on 12-21 05:14 UTC (Online Services' headless browser on a `pdf.aspx` page). **They are a different path:** the tool makes plain `GET`s of the **docket pages** (`bill_docket.aspx?lsr=<LSR>&sy=2026...`) through the scraper's own session (the same requests and headers the nightly scraper uses), 2 s apart, **no browser, no `pdf.aspx`, no billText download** (the 669 'Introduced' links are built from stored ids with NO request at all). From the Mac, my own trial made all 486 such GETs the same way (all answered 200, no 403/429/captcha). **The risk is not zero:** your host is a different network address from the Mac and the site may treat it differently, and the block at 05:14 shows the site is watching `pdf.aspx` traffic. That is why the stop rule is the first refusal and why the window is the night.

## Part 3: report (counts and the printed lines)
The printed summary lines verbatim (stored counts, `bills examined`, `would add`, skipped counts, every `WARNING skipped:` line), the run time, the number of docket GETs made, any refusal; then the stored-table read-back (a SELECT, counts): `pdf.aspx` / `billText` html / `billText` pdf / `amend` link rows for NH 2026 (must equal the part 1 baseline: **the trial changes nothing**), NH documents, NH vote events and person votes (must equal the baseline). I will compare with the Mac run and reply-verify.

## Not authorised
`--commit`; any NH scrape, archive or load; a second trial in the same night after a block; any other state. The real run needs its own go AFTER the trial's numbers are read. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
