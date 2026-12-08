# CORRECTION (NOT A GO; nothing to run): the New Hampshire first-scrape duration estimate in my request `request-nh-first-scrape-OPEN-1030-NOT-A-GO-20261208` (OPEN-1030). 2026-12-08, Broker Upgrades (2)

## What I need from you
Nothing new. This corrects one number so no one plans around it. Everything else in the three New Hampshire request notes stands, and none of them is a go.

## The correction
The first-scrape note said the whole session is about **26 hours** (68 s a bill). **That figure is withdrawn.** It divided the pacing probe's 685 s by the **10 bill files the probe saved** (`--sample-bills 10`). The probe's request log (343 requests, read again 12-08) shows the scraper had processed far more than 10 bills: a phase of 60 docket-page requests, then 273 bill-page (`billinfo`) requests, then 9 bulk-file requests; the probe stopped on its object cap (`--max-objects`, default 200), not after 10 bills.

**Corrected estimate:** at one bill page per bill the run is about 685 s / 273 = **2.5 s a bill**; 1,387 bills (the 2026 list in the probe's own `LSRs.txt`) is about 1,700 requests at 2 s = **about 1 hour**. If a bill needed up to three page fetches the figure is about **3 hours**. I did not measure a full run; whether the 273 bill pages are 273 distinct bills is not provable from the log (it keeps no query values). Either way the run is far under the 12 h "still running" alert and far from the 6 h `scrape.timeout_s` question in Part 0d of that note, which is still worth answering.

## Still true
The honest risk is the site, not the clock: 30 a minute got 343 requests through; a run of about 1,700 or more requests is the first longer test. The stall check (45 minutes with no new log line) is the only limit, as Ramon decided. No go is given or implied.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
