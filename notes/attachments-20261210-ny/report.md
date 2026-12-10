# Onboarding Probe — ny (New York)

**Classification:** YELLOW
**Run at:** 2026-12-10T17:55:04.285366+00:00  |  **Wall clock:** 202.6s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ny/probe-ny-20261210/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ny --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 9 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | PASS | dry scrape OK: 100 bill(s) in 200.3s |
| E | no | PASS | motion_classification.yaml has a 'ny' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 9 scraped session(s), 1 active
- active: 2025-2026
- site lists, our scraper's list lacks: none
- our list has, the site does not list: 2027

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: True
- WAF resilience profile: none
- no module-level RPM override found (NY_SCRAPELIB_RPM not set) -- platform default applies
- credential env-var references found in source: NEW_YORK_API_KEY (present: NEW_YORK_API_KEY; absent: none)

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 100 bill(s) in 200.3s
- wall clock: 200.3s, paced at 60 requests a minute
- objects written: 100
- sample: 100 bill(s) and 103 vote event(s) (203 objects); stopped by: bill limit (limits: 100 bills, 400 objects)
- avg per-bill latency: 2.00s
- warnings/errors logged during scrape: No active version for S11, assuming first
No active version for S12, assuming first
No active version for S13, assuming first
No active version for S16, assuming first
No active version for S17, assuming first
No active version for S18, assuming first
No active version for S19, assuming first
No active version for S20, assuming first
No active version for S21, assuming first
No active version for S22, assuming first
No active version for S23, assuming first
No active version for S24, assuming first
No active version for S25, assuming first
No active version for S26, assuming first
No active version for S27, assuming first
No active version for S233, assuming first
No active version for S29, assuming first
No active version for S30, assuming first
No active version for S31, assuming first
No active version for S32, assuming first
No active version for S33, assuming first
No active version for S34, assuming first
No active version for S35, assuming first
No active version for S37, assuming first
No active version for S38, assuming first
No active version for S39, assuming first
No active version for S41, assuming first
No active version for S42, assuming first
No active version for S43, assuming first
No active version for S44, assuming first
No active version for S45, assuming first
No active version for S46, assuming first
No active version for S47, assuming first
No active version for S48, assuming first
No active version for S50, assuming first
No active version for S51, assuming first
No active version for S52, assuming first
No active version for S53, assuming first
No active version for S55, assuming first
No active version for S57, assuming first
No active version for S58, assuming first
No active version for S59, assuming first
No active version for S60, assuming first
No active version for S61, assuming first
No active version for S62, assuming first
No active version for S63, assuming first
No active version for S64, assuming first
No active version for S65
- responses: 20 of up to 20 saved from 201 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET legislation.nysenate.gov/api/3/bills/2025: status 200, size 4042284 bytes, saved as response_001_GET_api-3-bills-2025.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S11: status 200, size 90963 bytes, saved as response_002_GET_api-3-bills-2025-S11.body
- responses: GET nyassembly.gov/leg/: status 200, size 12332 bytes, saved as response_003_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S12: status 200, size 16988 bytes, saved as response_004_GET_api-3-bills-2025-S12.body
- responses: GET nyassembly.gov/leg/: status 200, size 12431 bytes, saved as response_005_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S13: status 200, size 9929 bytes, saved as response_006_GET_api-3-bills-2025-S13.body
- responses: GET nyassembly.gov/leg/: status 200, size 12333 bytes, saved as response_007_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S14A: status 200, size 85238 bytes, saved as response_008_GET_api-3-bills-2025-S14A.body
- responses: GET nyassembly.gov/leg/: status 200, size 12330 bytes, saved as response_009_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S15A: status 200, size 45380 bytes, saved as response_010_GET_api-3-bills-2025-S15A.body
- responses: GET nyassembly.gov/leg/: status 200, size 12429 bytes, saved as response_011_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S16: status 200, size 32722 bytes, saved as response_012_GET_api-3-bills-2025-S16.body
- responses: GET nyassembly.gov/leg/: status 200, size 12330 bytes, saved as response_013_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S17: status 200, size 80485 bytes, saved as response_014_GET_api-3-bills-2025-S17.body
- responses: GET nyassembly.gov/leg/: status 200, size 12331 bytes, saved as response_015_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S18: status 200, size 19522 bytes, saved as response_016_GET_api-3-bills-2025-S18.body
- responses: GET nyassembly.gov/leg/: status 200, size 12431 bytes, saved as response_017_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S19: status 200, size 14106 bytes, saved as response_018_GET_api-3-bills-2025-S19.body
- responses: GET nyassembly.gov/leg/: status 200, size 12430 bytes, saved as response_019_GET_leg.body
- responses: GET legislation.nysenate.gov/api/3/bills/2025/S20: status 200, size 18897 bytes, saved as response_020_GET_api-3-bills-2025-S20.body
- responses: 0 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only
- request log: 201 request(s) made by the scraper, 201 line(s) in request-log.jsonl (not cut); the time is seconds since the dry scrape started, taken as each request began; no headers, form data or query values
- request log: no 403 or 429 answer

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'ny' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 2025-2026: 103 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
