# Onboarding Probe — wi (Wisconsin)

**Classification:** RED
**Run at:** 2026-12-02T05:29:58.445123+00:00  |  **Wall clock:** 84.2s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/wi/probe-wi-20261202/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction wi --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 47 scraped session(s), 2 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | FAIL | dry scrape raised: ValueError: Vote page https://docs.legis.wisconsin.gov/document/votes/2025/av0301 was refused (HTTP 429), not stored without its names |
| E | no | WARN | no motion_classification.yaml block for 'wi' yet |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | SKIP | gate D did not pass, so there is no sample to compare |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 47 scraped session(s), 2 active
- active: 2025, 2026S1
- site lists, our scraper's list lacks: none
- our list has, the site does not list: none

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (WI_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**FAIL** (blocking) — dry scrape raised: ValueError: Vote page https://docs.legis.wisconsin.gov/document/votes/2025/av0301 was refused (HTTP 429), not stored without its names
- wall clock: 83.2s, paced at 30 requests a minute
- objects written: 1
- avg per-bill latency: 83.17s
- warnings/errors logged during scrape: skipping URL https://docs.legis.wisconsin.gov/2025/proposals/my6/sen/joint_resolution
skipping URL https://docs.legis.wisconsin.gov/2025/proposals/my6/sen/resolution
- responses: 4 of up to 40 saved from 7 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/sen/bill: status 200, size 15138 bytes, saved as response_001_GET_2025-proposals-my6-sen-bill.body
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/sen/bill/sb1: status 200, size 22827 bytes, saved as response_002_GET_2025-proposals-my6-sen-bill-sb1.body
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/asm/bill: status 200, size 15161 bytes, saved as response_003_GET_2025-proposals-my6-asm-bill.body
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/asm/bill/ab1: status 200, size 26808 bytes, saved as response_004_GET_2025-proposals-my6-asm-bill-ab1.body
- responses: 3 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/sen/joint_resolution: refused, status 404, size 12866 bytes, saved as error_001_GET_2025-proposals-my6-sen-joint-resolution.http
- responses: GET docs.legis.wisconsin.gov/2025/proposals/my6/sen/resolution: refused, status 404, size 12830 bytes, saved as error_002_GET_2025-proposals-my6-sen-resolution.http
- responses: GET docs.legis.wisconsin.gov/document/votes/2025/av0301: refused, status 429, size 134 bytes, saved as error_003_GET_document-votes-2025-av0301.http
- traceback (gate D dry scrape), last 40 of 56 lines:

```
  File "/app/verify-jurisdiction", line 1177, in recording_request
    resp = real_request(method, url, *args, **kwargs)
  File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 619, in request
    raise HTTPError(resp)
scrapelib.HTTPError: 429 while retrieving https://docs.legis.wisconsin.gov/2025/related/votes/assembly/av0301

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/app/verify-jurisdiction", line 1338, in run_gate_d
    report = scraper.do_scrape(**kwargs)
  File "/opt/openstates-core/openstates/scrape/base.py", line 346, in do_scrape
    for obj in self.scrape(**kwargs) or []:
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/app/verify-jurisdiction", line 660, in cap_scrape_output
    for obj in flatten_scrape_output(objects):
               ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/app/verify-jurisdiction", line 637, in flatten_scrape_output
    for obj in objects or []:
               ^^^^^^^^^^^^^
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 120, in scrape
    yield from self.scrape_chamber(chamber, session)
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 143, in scrape_chamber
    yield from self.scrape_bill_list(chamber, session, url)
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 179, in scrape_bill_list
    yield from self.scrape_bill_history(bill, bill_url, chamber)
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 301, in scrape_bill_history
    yield self.add_vote(bill, actor, date, action, vote_url[0])
          ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 393, in add_vote
    self.add_house_votes(v, url)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 453, in add_house_votes
    self.vote_page_missing(url, exc)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/openstates-scrapers/scrapers/wi/bills.py", line 404, in vote_page_missing
    raise ValueError(
    ...<2 lines>...
    ) from exc
ValueError: Vote page https://docs.legis.wisconsin.gov/document/votes/2025/av0301 was refused (HTTP 429), not stored without its names
```


### Gate E

**WARN** (advisory) — no motion_classification.yaml block for 'wi' yet

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**SKIP** (blocking) — gate D did not pass, so there is no sample to compare

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

WAF/structural — needs a human scoping conversation before any fix ticket is filed (PLAN-push-button-onboarding.md §5 Stage 0's explicit red-state instruction).
