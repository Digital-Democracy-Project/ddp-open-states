# Onboarding Probe — tx (Texas)

**Classification:** YELLOW
**Run at:** 2026-12-03T19:50:20.408275+00:00  |  **Wall clock:** 26.9s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/tx/probe-tx-20261203/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction tx --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 52 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | PASS | dry scrape OK: 10 bill(s) in 22.0s |
| E | no | PASS | motion_classification.yaml has a 'tx' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 52 scraped session(s), 1 active
- active: 892
- site lists, our scraper's list lacks: none
- our list has, the site does not list: none

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: True
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (TX_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 10 bill(s) in 22.0s
- wall clock: 22.0s, paced at 60 requests a minute
- objects written: 10
- sample: 10 bill(s) and 0 vote event(s) (10 objects); stopped by: bill limit (limits: 10 bills, 200 objects)
- avg per-bill latency: 2.20s
- votes scraper (separate, the bills sample had none): 20 vote event(s), stopped by: vote cap (cap 20 vote events)
- votes scraper: HB 4 'passage': stated absent 0 no 6 not voting 0 yes 87 / named absent 57 no 6 not voting 0 yes 87 -> DIFFER
- votes scraper: HB 4 'instruct the Sergeant-at-Arms, or officers appoint': stated absent 0 no 7 not voting 0 yes 88 / named absent 55 no 7 not voting 0 yes 88 -> DIFFER
- votes scraper: SB 5 'Senate Rule 7.18 and the Constitutional Rule requi': stated no 0 not voting 0 yes 30 / named no 0 not voting 0 yes 30 -> match
- warnings/errors logged during scrape: Skipping public hearing action with no date
Skipping public hearing action with no date
Skipping public hearing action with no date
- responses: 17 of up to 20 saved from 17 request(s) the scraper made, 0 skipped as over 5 MB, 0 not saved (error); no request headers, form data or query values are recorded
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 1.xml: status 200, size 22136 bytes, saved as response_001_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-1-xml.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 10.xml: status 200, size 2738 bytes, saved as response_002_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-10-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 40014 bytes, saved as response_003_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 12.xml: status 200, size 6106 bytes, saved as response_004_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-12-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39062 bytes, saved as response_005_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 13.xml: status 200, size 2599 bytes, saved as response_006_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-13-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39084 bytes, saved as response_007_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 15.xml: status 200, size 15185 bytes, saved as response_008_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-15-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39552 bytes, saved as response_009_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 16.xml: status 200, size 17810 bytes, saved as response_010_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-16-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39923 bytes, saved as response_011_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 17.xml: status 200, size 11611 bytes, saved as response_012_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-17-xml.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 18.xml: status 200, size 18692 bytes, saved as response_013_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-18-xml.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 19.xml: status 200, size 3178 bytes, saved as response_014_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-19-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39927 bytes, saved as response_015_GET_BillLookup-Companions-aspx.body
- responses: GET ftp.legis.state.tx.us/bills/892/billhistory/house_bills/HB00001_HB00099/HB 2.xml: status 200, size 6871 bytes, saved as response_016_GET_bills-892-billhistory-house-bills-HB00001-HB00099-HB-2-xml.body
- responses: GET capitol.texas.gov/BillLookup/Companions.aspx: status 200, size 39008 bytes, saved as response_017_GET_BillLookup-Companions-aspx.body
- responses: 0 of up to 5 refusals (raised HTTP errors) saved, 0 more not saved (cap reached); allow-listed headers and the first 64 KB of the body only
- ftp data ports (OPEN-1134): 26 data connection(s), 26 distinct port(s), min 19782, max 55333, ports [19782, 19785, 19801, 19858, 19867, 19896, 19945, 20087, 20120, 54658, 54661, 54674, 54694, 54700, 54712, 54724, 54760, 54768, 54789, 54796, 54850, 55025, 55094, 55159, 55218, 55333]; port numbers only, the server's address is never recorded

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'tx' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 892: 20 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
