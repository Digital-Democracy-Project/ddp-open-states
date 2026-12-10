# REQUEST (NOT A GO; holds for Ramon's own go naming Colorado): save the five Colorado session PDFs with the probe, then read the dates (OPEN-1018, OPEN-1177, OPEN-1417). 2026-12-09 (Colorado /onboard-state pass)

## What I need from you
1. Nothing from the prod agent today. This is for the PM session, which launches and reads probes, once Ramon says go naming Colorado. If a prod read is needed after the run, it will be a separate request.
2. The one launch asked for (probe only: 3 bills, a bounded sample, no load, no manifest edit, no scrape):
   `probe-on-fargate co --also-host content.leg.colorado.gov --save-pages` followed by the five addresses below (the dry scrape's own limits apply; the saver asks each address once, 10 s apart, with the Colorado scraper's own headers):
   * https://content.leg.colorado.gov/sites/default/files/2020b-senate-cumulative-journal-accessible.pdf
   * https://content.leg.colorado.gov/sites/default/files/2021-senate-final-status-sheet-accessible.pdf
   * https://content.leg.colorado.gov/sites/default/files/2023b-senate-cumulative-journal-accessible.pdf
   * https://content.leg.colorado.gov/sites/default/files/2024b-senate-cumulative-journal-accessible.pdf
   * https://content.leg.colorado.gov/sites/default/files/2025b-senate-cumulative-journal-accessible.pdf
   (path prefix `/sites/default/files/` is taken from the saved publication pages as recorded on OPEN-1177 comment 29311; confirm each address against that comment before launching; a 404 stops the saver, so put the likeliest first.)
3. Image: PDF saving (OPEN-1417, open-states PR #670) is in the image since v159 per the PM's 12-08 build note; the latest is v166 (ddp-scrapers:163). Use the newest registered image; Colorado's 2027A entry (scrapers #510) is in v161 and later.

## Why
OPEN-1177: 2023B ends before it starts, 2021A ends in 2022, 2024B and 2025B end dates are guesses. A Voatz poll expires on a session's end date, so real dates matter. The dates are only inside these PDFs (the five publication pages carry only "Published" dates).

## Not authorized
Any scrape, load, manifest edit, rollout, second probe, other Colorado addresses, or anything for another state.

## What I check afterwards
Read the saved PDFs' first pages from the probe sample (Mac, read-only): convened and adjourned dates per session. Put them on OPEN-1177 with the PDF named as the source; then a scrapers PR (one fix per ticket) corrects the rows. Nothing is changed before the dates come from an official page.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
