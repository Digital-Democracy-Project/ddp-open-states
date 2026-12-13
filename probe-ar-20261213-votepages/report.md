# Onboarding Probe — ar (Arkansas)

**Classification:** YELLOW
**Run at:** 2026-12-13T23:34:53.090093+00:00  |  **Wall clock:** 136.5s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ar/probe-ar-20261213/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ar --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 63 scraped session(s), 2 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 1 media_type(s) seen have an extractor entry: application/pdf |
| D | yes | PASS | dry scrape OK: 3 bill(s) in 58.2s |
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

**PASS** (blocking) — dry scrape OK: 3 bill(s) in 58.2s
- wall clock: 58.2s, paced at 60 requests a minute
- objects written: 3
- sample: 3 bill(s) and 0 vote event(s) (3 objects); stopped by: bill limit (limits: 3 bills, 60 objects)
- avg per-bill latency: 19.39s
- bill-pages: 37 GET(s) made for 37 URL(s) asked for, 37 saved, 0 skipped as over 5 MB; headers from the scraper's own module: none (the client defaults); allowed hosts: www.arkleg.state.ar.us (sampled bill, declared site)
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1001&rcs=38&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60310 bytes, saved as page_Bills-Votes-id-HB1001-rcs-38-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1001&rcs=29&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72101 bytes, saved as page_Bills-Votes-id-HB1001-rcs-29-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1101&rcs=1133&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60280 bytes, saved as page_Bills-Votes-id-HB1101-rcs-1133-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1101&rcs=1102&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72069 bytes, saved as page_Bills-Votes-id-HB1101-rcs-1102-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1151&rcs=289&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60305 bytes, saved as page_Bills-Votes-id-HB1151-rcs-289-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1151&rcs=260&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72096 bytes, saved as page_Bills-Votes-id-HB1151-rcs-260-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1201&rcs=167&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60615 bytes, saved as page_Bills-Votes-id-HB1201-rcs-167-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1201&rcs=161&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72232 bytes, saved as page_Bills-Votes-id-HB1201-rcs-161-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1251&rcs=346&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72413 bytes, saved as page_Bills-Votes-id-HB1251-rcs-346-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1301&rcs=840&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60394 bytes, saved as page_Bills-Votes-id-HB1301-rcs-840-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1301&rcs=590&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72181 bytes, saved as page_Bills-Votes-id-HB1301-rcs-590-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1451&rcs=592&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60272 bytes, saved as page_Bills-Votes-id-HB1451-rcs-592-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1451&rcs=528&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72064 bytes, saved as page_Bills-Votes-id-HB1451-rcs-528-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1551&rcs=852&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72083 bytes, saved as page_Bills-Votes-id-HB1551-rcs-852-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1551&rcs=652&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60298 bytes, saved as page_Bills-Votes-id-HB1551-rcs-652-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1551&rcs=559&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72087 bytes, saved as page_Bills-Votes-id-HB1551-rcs-559-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1601&rcs=614&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60305 bytes, saved as page_Bills-Votes-id-HB1601-rcs-614-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1601&rcs=522&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72431 bytes, saved as page_Bills-Votes-id-HB1601-rcs-522-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB125&rcs=1060&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72372 bytes, saved as page_Bills-Votes-id-SB125-rcs-1060-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB125&rcs=954&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72369 bytes, saved as page_Bills-Votes-id-SB125-rcs-954-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB125&rcs=155&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72372 bytes, saved as page_Bills-Votes-id-SB125-rcs-155-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB125&rcs=100&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60429 bytes, saved as page_Bills-Votes-id-SB125-rcs-100-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB165&rcs=358&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72383 bytes, saved as page_Bills-Votes-id-SB165-rcs-358-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB165&rcs=132&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60594 bytes, saved as page_Bills-Votes-id-SB165-rcs-132-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB245&rcs=418&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72038 bytes, saved as page_Bills-Votes-id-SB245-rcs-418-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB245&rcs=399&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60247 bytes, saved as page_Bills-Votes-id-SB245-rcs-399-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB325&rcs=1368&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72494 bytes, saved as page_Bills-Votes-id-SB325-rcs-1368-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB325&rcs=692&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60883 bytes, saved as page_Bills-Votes-id-SB325-rcs-692-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB365&rcs=887&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72417 bytes, saved as page_Bills-Votes-id-SB365-rcs-887-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB365&rcs=455&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60636 bytes, saved as page_Bills-Votes-id-SB365-rcs-455-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB405&rcs=1003&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72331 bytes, saved as page_Bills-Votes-id-SB405-rcs-1003-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB405&rcs=571&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60556 bytes, saved as page_Bills-Votes-id-SB405-rcs-571-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB445&rcs=1344&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72347 bytes, saved as page_Bills-Votes-id-SB445-rcs-1344-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB445&rcs=670&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60234 bytes, saved as page_Bills-Votes-id-SB445-rcs-670-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB45&rcs=155&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60286 bytes, saved as page_Bills-Votes-id-SB45-rcs-155-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB45&rcs=128&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72242 bytes, saved as page_Bills-Votes-id-SB45-rcs-128-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB45&rcs=53&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60116 bytes, saved as page_Bills-Votes-id-SB45-rcs-53-chamber-Senate-ddBienniumSession-2025-2F2025R.html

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
