# Onboarding Probe — ar (Arkansas)

**Classification:** YELLOW
**Run at:** 2026-12-13T23:22:37.826313+00:00  |  **Wall clock:** 157.7s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ar/probe-ar-20261213/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ar --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 63 scraped session(s), 2 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 1 media_type(s) seen have an extractor entry: application/pdf |
| D | yes | PASS | dry scrape OK: 3 bill(s) in 55.2s |
| E | no | PASS | motion_classification.yaml has a 'ar' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | WARN | no vote events in the sample, so no keys were compared |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 63 scraped session(s), 2 active
- active: 2026S1, 2027
- site lists, our scraper's list lacks: none
- our list has, the site does not list: Regular Session, 2014

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (AR_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 1 media_type(s) seen have an extractor entry: application/pdf

### Gate D

**PASS** (blocking) — dry scrape OK: 3 bill(s) in 55.2s
- wall clock: 55.2s, paced at 60 requests a minute
- objects written: 3
- sample: 3 bill(s) and 0 vote event(s) (3 objects); stopped by: bill limit (limits: 3 bills, 60 objects)
- avg per-bill latency: 18.39s
- bill-pages: 50 GET(s) made for 25 URL(s) asked for, 25 saved, 0 skipped as over 5 MB; headers from the scraper's own module: none (the client defaults); allowed hosts: www.arkleg.state.ar.us (sampled bill, declared site)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1001: status 200, size 76480 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1001.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1001&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1051: status 200, size 68158 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1051.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1051&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1101: status 200, size 77103 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1101.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1101&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1151: status 200, size 69360 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1151.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1151&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1201: status 200, size 69320 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1201.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1201&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1251: status 200, size 69865 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1251.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1251&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1301: status 200, size 85318 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1301.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1301&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1351: status 200, size 59004 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1351.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1351&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1401: status 200, size 55249 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1401.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1401&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1451: status 200, size 78746 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1451.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1451&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1501: status 200, size 60338 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1501.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1501&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1551: status 200, size 85949 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1551.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1551&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1601: status 200, size 79933 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1601.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1601&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB5: status 200, size 75099 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB5.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB5&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB45: status 200, size 85571 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB45.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB45&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB85: status 200, size 55606 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB85.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB85&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB125: status 200, size 71535 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB125.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB125&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB165: status 200, size 68777 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB165.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB165&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB205: status 200, size 69290 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB205.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB205&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB245: status 200, size 69282 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB245.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB245&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB285: status 200, size 67357 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB285.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB285&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB325: status 200, size 77911 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB325.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB325&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB365: status 200, size 73381 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB365.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB365&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB405: status 200, size 68700 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB405.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB405&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB445: status 200, size 76170 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB445.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB445&ddBienniumSession=2025%2F2025R)

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'ar' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**WARN** (blocking) — no vote events in the sample, so no keys were compared
- probed session 2027: 0 vote event file(s)
- session 2026S1: dry scrape pass, 0 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
