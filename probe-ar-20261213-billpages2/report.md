# Onboarding Probe — ar (Arkansas)

**Classification:** YELLOW
**Run at:** 2026-12-13T23:53:49.442273+00:00  |  **Wall clock:** 153.4s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ar/probe-ar-20261213/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ar --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 63 scraped session(s), 2 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 1 media_type(s) seen have an extractor entry: application/pdf |
| D | yes | PASS | dry scrape OK: 3 bill(s) in 55.1s |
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

**PASS** (blocking) — dry scrape OK: 3 bill(s) in 55.1s
- wall clock: 55.1s, paced at 60 requests a minute
- objects written: 3
- sample: 3 bill(s) and 0 vote event(s) (3 objects); stopped by: bill limit (limits: 3 bills, 60 objects)
- avg per-bill latency: 18.35s
- bill-pages: 48 GET(s) made for 24 URL(s) asked for, 24 saved, 0 skipped as over 5 MB; headers from the scraper's own module: none (the client defaults); allowed hosts: www.arkleg.state.ar.us (sampled bill, declared site)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB25: status 200, size 79086 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB25.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB25&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB65: status 200, size 71295 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB65.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB65&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB105: status 200, size 71266 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB105.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB105&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB145: status 200, size 55294 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB145.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB145&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB185: status 200, size 68755 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB185.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB185&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB225: status 200, size 55644 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB225.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB225&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB265: status 200, size 87324 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB265.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB265&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB305: status 200, size 76850 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB305.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB305&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB345: status 200, size 87668 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB345.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB345&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB385: status 200, size 75401 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB385.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB385&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB425: status 200, size 84375 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB425.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB425&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=SB465: status 200, size 55676 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-SB465.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=SB465&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1026: status 200, size 68438 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1026.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1026&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1076: status 200, size 59854 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1076.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1076&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1126: status 200, size 69346 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1126.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1126&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1176: status 200, size 69341 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1176.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1176&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1226: status 200, size 69315 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1226.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1226&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1276: status 200, size 69241 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1276.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1276&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1326: status 200, size 79363 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1326.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1326&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1376: status 200, size 57013 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1376.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1376&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1426: status 200, size 80092 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1426.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1426&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1476: status 200, size 88836 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1476.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1476&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1526: status 200, size 79499 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1526.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1526&ddBienniumSession=2025%2F2025R)
- bill-pages: https://www.arkleg.state.ar.us/assembly/2025/2025R/Pages/BillInformation.aspx?measureno=HB1576: status 200, size 78675 bytes, saved as page_assembly-2025-2025R-Pages-BillInformation-aspx-measureno-HB1576.html (after 1 redirect(s) to https://www.arkleg.state.ar.us/Bills/Detail?measureno=HB1576&ddBienniumSession=2025%2F2025R)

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
