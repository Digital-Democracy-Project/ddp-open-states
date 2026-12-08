# REQUEST (NOT A GO): the next Colorado probe, five publication pages that hold each special session's journal and status sheet (OPEN-1018, OPEN-1177). Launched and read by the PM session only on Ramon's go naming Colorado. 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** A Fargate probe task launched by the PM session; no database, nothing for the prod agent to run. Ramon has given no go for this probe.

## What the 17:20Z probe settled, and what it did not
The House and Senate "Session End Documents" pages (both 200, saved) list, per year, the documents the legislature publishes for each session. **Settled (names):** the official list of extraordinary sessions is **2017 1st, 2020 1st (the House page calls it "2020 1st/2nd"), 2023 1st, 2024 2nd and 2025 1st Extraordinary Session**, each with its own cumulative journal; regular sessions are listed by year (2019 to 2026, one regular session a year, and a "Final Status Sheet" for each). That matches our scraper's special sessions 2017B, 2020B, 2023B, 2024B, 2025B by name. **Not settled: any start or end date.** The two pages carry titles and links only (each "View Document" is a publication page on content.leg.colorado.gov); the dates sit inside those publication pages or their journal / status-sheet files.

## The command (PM session, image v158 / revision 155)
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate co --also-host content.leg.colorado.gov \
    --save-pages https://content.leg.colorado.gov/publications/2023-1st-extraordinary-session-cumulative-senate-journal \
                 https://content.leg.colorado.gov/publications/2024-2nd-extraordinary-session-cumulative-senate-journal \
                 https://content.leg.colorado.gov/publications/2025-1st-extraordinary-session-cumulative-senate-journal \
                 https://content.leg.colorado.gov/publications/2021-senate-final-status-sheet \
                 https://content.leg.colorado.gov/publications/2020-1st-extraordinary-session-cumulative-senate-journal )
```
All five addresses are links on the saved Senate session-end page (copied, not guessed). They cover the dates OPEN-1177 needs: 2023B (our end date is before its start), 2024B and 2025B (end dates marked TODO), 2020B, and 2021A (our end 2022-06-08 looks wrong: the legislature lists a 2021 and a 2022 regular session separately, so the 2021 final status sheet should show the real end). `--save-pages` stops at the first refusal and saves up to 8 pages; the order is by how much each date matters. **Limit I cannot judge from here:** these are HTML publication pages; whether the dates are in the page text or only in the PDF it links is unknown until read. If only in a PDF, the next request names the PDF address from the saved page, and whether the probe can save a PDF is a question for the PM (its `--save-pages` is for HTML pages; the scraper's own document saver is `--save-documents` for bills).

## What I read afterwards (Mac side)
Each page's status and size; the page text for the session dates or a posted date; the link to the journal or status-sheet file. Then I record the dates on OPEN-1177 and OPEN-1018; no fix is built until a date comes from an official page.

## Not authorized
Any other state or host; more than these pages; a scrape; any write to production; Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
