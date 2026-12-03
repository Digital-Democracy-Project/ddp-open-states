# Onboarding Probe — wv (West Virginia)

**Classification:** YELLOW
**Run at:** 2026-12-03T19:50:33.941287+00:00  |  **Wall clock:** 732.6s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/wv/probe-wv-20261203/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction wv --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 34 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 3 media_type(s) seen have an extractor entry: application/pdf, application/vnd.openxmlformats-officedocument.wordprocessingml.document, text/html |
| D | yes | PASS | dry scrape OK: 500 bill(s) in 723.0s |
| E | no | PASS | motion_classification.yaml has a 'wv' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 34 scraped session(s), 1 active
- active: 2026
- site lists, our scraper's list lacks: none
- our list has, the site does not list: none

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (WV_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 3 media_type(s) seen have an extractor entry: application/pdf, application/vnd.openxmlformats-officedocument.wordprocessingml.document, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 500 bill(s) in 723.0s
- wall clock: 723.0s, paced at 60 requests a minute
- objects written: 500
- sample: 500 bill(s) and 210 vote event(s) (710 objects); stopped by: bill limit (limits: 500 bills, 1500 objects)
- avg per-bill latency: 1.45s
- responses: 40 of up to 40 saved from 711 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_all_bills.cfm: status 200, size 688288 bytes, saved as response_001_GET_Bill-Status-Bills-all-bills-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 68346 bytes, saved as response_002_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00083.pdf: status 200, size 50877 bytes, saved as response_003_GET_legisdocs-2026-RS-votes-house-00083-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00084.pdf: status 200, size 51367 bytes, saved as response_004_GET_legisdocs-2026-RS-votes-house-00084-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00084.pdf: status 200, size 51367 bytes, saved as response_005_GET_legisdocs-2026-RS-votes-house-00084-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00083.pdf: status 200, size 50877 bytes, saved as response_006_GET_legisdocs-2026-RS-votes-house-00083-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/senate/02-06-0047.pdf: status 200, size 415318 bytes, saved as response_007_GET_legisdocs-2026-RS-votes-senate-02-06-0047-pdf.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 41542 bytes, saved as response_008_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 40622 bytes, saved as response_009_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 64363 bytes, saved as response_010_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00409.pdf: status 200, size 51247 bytes, saved as response_011_GET_legisdocs-2026-RS-votes-house-00409-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00411.pdf: status 200, size 51179 bytes, saved as response_012_GET_legisdocs-2026-RS-votes-house-00411-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00411.pdf: status 200, size 51179 bytes, saved as response_013_GET_legisdocs-2026-RS-votes-house-00411-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00409.pdf: status 200, size 51247 bytes, saved as response_014_GET_legisdocs-2026-RS-votes-house-00409-pdf.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/senate/01-29-0017.pdf: status 200, size 415539 bytes, saved as response_015_GET_legisdocs-2026-RS-votes-senate-01-29-0017-pdf.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 40112 bytes, saved as response_016_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38558 bytes, saved as response_017_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 41096 bytes, saved as response_018_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 40310 bytes, saved as response_019_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38542 bytes, saved as response_020_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38352 bytes, saved as response_021_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 41362 bytes, saved as response_022_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38446 bytes, saved as response_023_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 40317 bytes, saved as response_024_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 42104 bytes, saved as response_025_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 48895 bytes, saved as response_026_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/legisdocs/2026/RS/votes/senate/01-23-0005.pdf: status 200, size 415152 bytes, saved as response_027_GET_legisdocs-2026-RS-votes-senate-01-23-0005-pdf.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38933 bytes, saved as response_028_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38947 bytes, saved as response_029_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38597 bytes, saved as response_030_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 39329 bytes, saved as response_031_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 41431 bytes, saved as response_032_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38783 bytes, saved as response_033_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38350 bytes, saved as response_034_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 41699 bytes, saved as response_035_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38856 bytes, saved as response_036_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 42025 bytes, saved as response_037_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 38822 bytes, saved as response_038_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 39370 bytes, saved as response_039_GET_Bill-Status-Bills-history-cfm.body
- responses: GET www.wvlegislature.gov/Bill_Status/Bills_history.cfm: status 200, size 56274 bytes, saved as response_040_GET_Bill-Status-Bills-history-cfm.body
- responses: 0 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only
- documents: 9 GET(s) made (cap 9), 9 saved (3 html, 3 pdf, 3 docx), 0 skipped as over 5 MB

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'wv' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 2026: 210 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
