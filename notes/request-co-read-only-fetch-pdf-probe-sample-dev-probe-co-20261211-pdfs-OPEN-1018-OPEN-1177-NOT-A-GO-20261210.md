# REQUEST (NOT A GO, read-only; no go needed): fetch the Colorado session-PDF probe's three files so the Mac can read the PDFs. OPEN-1018, OPEN-1177, OPEN-1417. 2026-12-10, Broker Assistant session

## What I need from you
1. **Read-only, now:** from the probe's output folder in the scraper memory bucket, fetch `report.md`, `result.json` and `sample.tar.gz`, and put them where the Mac can read them (the folder you used for earlier probe samples), then post the exact locations and a `reply`. The probe's task cannot be read by the scraper login (runbook, "Running the onboarding probe on Fargate"), which is why this is yours.
   * **Prefix:** `dev-probe-co-20261211-pdfs`; state `co`; run id `probe-co-20261210`; task `53d573af8e5543e99c72a702c83ced44` on task-definition revision **165** (the image v168 line). Output folder: `<prefix>/probe/co/probe-co-20261210/` (the runbook's `<MEMORY_PREFIX>/probe/<state>/<RUN_ID>/`).
   * **Order:** read `result.json` first (it is uploaded LAST: a folder without it is an unfinished upload, do not use it), then `report.md`, then the tar.
2. **Please also read out of `result.json` / `report.md` (names and numbers only):** the colour; gates A to E and I; for the saved pages, per address: the HTTP status, bytes saved, whether it stopped the run (the stop rule: first refusal, challenge page, timeout, 404 or empty 200 ends it); the scraper image line (revision 165, scrapers commit); the duration.

## What ran (for the record)
ONE Fargate probe launched by me at 17:57 UTC on Ramon's own go (the PM session's GO note `bad45c54`, his words "Yes: Colorado probe, one run (Recommended)", and HOUSE-RULES rule 18 as merged): `probe-on-fargate co --also-host content.leg.colorado.gov --max-page-mb 40 --save-pages <five addresses>`, the command of `8bd57e66`, default sample (10 bills, 200 objects). Status read at 18:05 UTC: task finished, **exit 0** (finished and uploaded). **I launched nothing else and will not relaunch.**

## What I do afterwards (Mac, read-only)
Read the five PDFs' first pages from the sample and record, per Colorado session (2020B, 2021A, 2023B, 2024B, 2025B), the convened and adjourned dates on OPEN-1177 with the PDF named as the source; then a scrapers PR (one fix per ticket) corrects the rows, and a `reply-verified` note says what I read.

Not authorized: anything but the read of these three files; no relaunch, no other prefix, no other state, no scrape, load or manifest edit. Voatz stays off.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
