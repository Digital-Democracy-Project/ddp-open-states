# Onboarding Probe — de (Delaware)

**Classification:** YELLOW
**Run at:** 2026-12-02T05:40:26.191128+00:00  |  **Wall clock:** 432.5s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/de/probe-de-20261202/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction de --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 15 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | PASS | dry scrape OK: 100 bill(s) in 431.8s |
| E | no | WARN | no motion_classification.yaml block for 'de' yet |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 15 scraped session(s), 1 active
- active: 153
- site lists, our scraper's list lacks: none
- our list has, the site does not list: none

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (DE_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 100 bill(s) in 431.8s
- wall clock: 431.8s, paced at 150 requests a minute
- objects written: 100
- sample: 100 bill(s) and 136 vote event(s) (236 objects); stopped by: bill limit (limits: 100 bills, 400 objects)
- avg per-bill latency: 4.32s
- warnings/errors logged during scrape: No actions returned for HB 481
No actions returned for HB 479
No actions returned for HB 401
- responses: 20 of up to 20 saved from 749 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET legis.delaware.gov/: status 200, size 61667 bytes, saved as response_001_GET_index.body
- responses: POST legis.delaware.gov/json/Search/GetFullLegislatorList: status 200, size 36974 bytes, saved as response_002_POST_json-Search-GetFullLegislatorList.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 31652 bytes, saved as response_003_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 57009 bytes, saved as response_004_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 48246 bytes, saved as response_005_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 32546 bytes, saved as response_006_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 47577 bytes, saved as response_007_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 36876 bytes, saved as response_008_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 42070 bytes, saved as response_009_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 44734 bytes, saved as response_010_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 31583 bytes, saved as response_011_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 39681 bytes, saved as response_012_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 53669 bytes, saved as response_013_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 30498 bytes, saved as response_014_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 30604 bytes, saved as response_015_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 32131 bytes, saved as response_016_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 34378 bytes, saved as response_017_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 36455 bytes, saved as response_018_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 34814 bytes, saved as response_019_POST_json-AllLegislation-GetAllLegislation.body
- responses: POST legis.delaware.gov/json/AllLegislation/GetAllLegislation: status 200, size 43298 bytes, saved as response_020_POST_json-AllLegislation-GetAllLegislation.body
- responses: 0 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only

### Gate E

**WARN** (advisory) — no motion_classification.yaml block for 'de' yet

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 153: 136 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: ['E']. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
