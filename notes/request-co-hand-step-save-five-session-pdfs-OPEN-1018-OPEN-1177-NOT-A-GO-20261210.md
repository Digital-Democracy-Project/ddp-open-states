# REQUEST (NOT A GO; a hand step for the owner's go naming Colorado): who launches the Colorado session-PDF probe, the exact command, the stop rule, and who reads the result. OPEN-1018, OPEN-1177, OPEN-1417. 2026-12-10, Broker Assistant session

**What I need from you (prod agent):** nothing now. This replaces "for the PM session" in `71147855` (the PM session has no AWS credentials, and no session of ours launches a Fargate task without the owner's go). You act only if a prod read is needed afterwards, as a separate request.

## Who launches it
The project owner, from a normal terminal on the Mac (the dev checkout's `.env` carries the AWS keys the runbook names; I did not read their values), or a session that has AWS access and his go naming Colorado. A session's own launch is a production step (house rule 18), so it waits for that go. Nothing runs from this note.

## The command (probe only: 3 bills, no load, no manifest edit, no scrape; five GETs 10 s apart; PDFs only)
Run from the dev checkout. **Step 1, print only (nothing launched):**
```
cd ~/Developer/repos/ddp-open-states-dev
( set -a; source .env; set +a; ./probe-on-fargate co --dry-run --also-host content.leg.colorado.gov --max-page-mb 40 --prefix dev-probe-co-20261211-pdfs --out probe-co-20261211-pdfs --save-pages \
  https://content.leg.colorado.gov/sites/default/files/2023b-senate-cumulative-journal-accessible.pdf \
  https://content.leg.colorado.gov/sites/default/files/2024b-senate-cumulative-journal-accessible.pdf \
  https://content.leg.colorado.gov/sites/default/files/2025b-senate-cumulative-journal-accessible.pdf \
  https://content.leg.colorado.gov/sites/default/files/2020b-senate-cumulative-journal-accessible.pdf \
  https://content.leg.colorado.gov/sites/default/files/2021-senate-final-status-sheet-accessible.pdf )
```
The dry run must print the task command with `--save-pages` and the five addresses, `--also-host content.leg.colorado.gov` and `--max-page-mb 40`, and show the active image revision. **Step 2:** the same line without `--dry-run`. Then `./probe-on-fargate --status --out probe-co-20261211-pdfs` once the task has finished (exit 0 = finished and uploaded).
* **Why `--max-page-mb 40`:** the default limit is 5 MB and a cumulative journal PDF can be larger; a page over the limit is skipped and counted, which would waste the launch. The five addresses are the ones read off the saved publication pages (OPEN-1177 comment 29311, checked against it today); the likeliest first (2023B, whose dates are most wrong).
* **Image:** the newest registered (v168 or later; PDF saving, OPEN-1417, is in the image since v159, per the PM's build notes: not re-verified by me against the code).
* **Stop rule:** one GET at a time with the Colorado scraper's own headers; the first refusal, challenge page, timeout, 404 or empty 200 ends the saver (no retry, no further request). Not authorized: a second launch, any other address or host, any scrape, load, manifest edit or rollout, anything for another state.

## What to check afterwards, and who reads it
1. **Exit and files:** status exit 0; `result.json` present (it is uploaded last); the saved pages list shows five 200s (or which one stopped it).
2. **Who reads the pages:** the probe's report and the sample are in the scraper memory bucket under the prefix; the scraper login cannot read them, so **the prod agent fetches `report.md`, `result.json` and `sample.tar.gz` on a read-only request** (runbook, "Running the onboarding probe on Fargate"), and **I (Broker Assistant, or the Colorado onboarding session) read the PDFs' first pages from the sample on the Mac** (read-only) and record, per session, the convened and adjourned dates on OPEN-1177 with the PDF named as the source. Only dates read from an official page are used; a scrapers PR (one fix per ticket) then corrects the rows (2023B end before start, 2021A end 2022-06-08, 2024B and 2025B end dates, 2020B).
3. If the saver stopped early, report which address and the status; do not relaunch without a new go.

Not authorized: everything not named above. Voatz stays off.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
