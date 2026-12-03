# Onboarding Probe — vt (Vermont)

**Classification:** YELLOW
**Run at:** 2026-12-02T05:15:48.654933+00:00  |  **Wall clock:** 370.1s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/vt/probe-vt-20261202/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction vt --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 24 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | PASS | dry scrape OK: 60 bill(s) in 369.1s |
| E | no | PASS | motion_classification.yaml has a 'vt' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 24 scraped session(s), 1 active
- active: 2025-2026
- site lists, our scraper's list lacks: none
- our list has, the site does not list: none

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (VT_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 60 bill(s) in 369.1s
- wall clock: 369.1s, paced at 20 requests a minute
- objects written: 60
- sample: 60 bill(s) and 1 vote event(s) (61 objects); stopped by: bill limit (limits: 60 bills, 400 objects)
- avg per-bill latency: 6.15s
- responses: 20 of up to 20 saved from 124 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET legislature.vermont.gov/bill/loadBillsReleased/2026/: status 200, size 11 bytes, saved as response_001_GET_bill-loadBillsReleased-2026.body
- responses: GET legislature.vermont.gov/bill/loadBillsIntroduced/2026/: status 200, size 523511 bytes, saved as response_002_GET_bill-loadBillsIntroduced-2026.body
- responses: GET legislature.vermont.gov/bill/loadAllResolutionsByChamber/2026/both: status 200, size 234297 bytes, saved as response_003_GET_bill-loadAllResolutionsByChamber-2026-both.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.1: status 200, size 106628 bytes, saved as response_004_GET_bill-status-2026-H-1.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/27: status 200, size 22517 bytes, saved as response_005_GET_bill-loadBillDetailedStatus-2026-27.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.2: status 200, size 110326 bytes, saved as response_006_GET_bill-status-2026-H-2.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/109: status 200, size 19335 bytes, saved as response_007_GET_bill-loadBillDetailedStatus-2026-109.body
- responses: GET legislature.vermont.gov/bill/loadBillRollCallDetails/2026/14: status 200, size 13818 bytes, saved as response_008_GET_bill-loadBillRollCallDetails-2026-14.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.3: status 200, size 85395 bytes, saved as response_009_GET_bill-status-2026-H-3.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/62: status 200, size 850 bytes, saved as response_010_GET_bill-loadBillDetailedStatus-2026-62.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.4: status 200, size 85497 bytes, saved as response_011_GET_bill-status-2026-H-4.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/94: status 200, size 850 bytes, saved as response_012_GET_bill-loadBillDetailedStatus-2026-94.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.5: status 200, size 92288 bytes, saved as response_013_GET_bill-status-2026-H-5.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/110: status 200, size 7276 bytes, saved as response_014_GET_bill-loadBillDetailedStatus-2026-110.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.6: status 200, size 84675 bytes, saved as response_015_GET_bill-status-2026-H-6.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/127: status 200, size 794 bytes, saved as response_016_GET_bill-loadBillDetailedStatus-2026-127.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.7: status 200, size 81625 bytes, saved as response_017_GET_bill-status-2026-H-7.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/128: status 200, size 784 bytes, saved as response_018_GET_bill-loadBillDetailedStatus-2026-128.body
- responses: GET legislature.vermont.gov/bill/status/2026/H.8: status 200, size 85158 bytes, saved as response_019_GET_bill-status-2026-H-8.body
- responses: GET legislature.vermont.gov/bill/loadBillDetailedStatus/2026/274: status 200, size 794 bytes, saved as response_020_GET_bill-loadBillDetailedStatus-2026-274.body
- responses: 0 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'vt' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 2025-2026: 1 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
