# Onboarding Probe — co (Colorado)

**Classification:** YELLOW
**Run at:** 2026-12-10T17:58:44.528706+00:00  |  **Wall clock:** 360.2s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/co/probe-co-20261210/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction co --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 16 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 1 media_type(s) seen have an extractor entry: application/pdf |
| D | yes | PASS | dry scrape OK: 10 bill(s) in 318.2s |
| E | no | PASS | motion_classification.yaml has a 'co' block |
| F | no | PASS | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): backward (10 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 16 scraped session(s), 1 active
- active: 2026A
- site lists, our scraper's list lacks: none
- our list has, the site does not list: 2011 Regular Session, 2012 First Extraordinary Session, 2012 Regular Session, 2013 Regular/Special Session, 2014 Legislative Session, 2015 Legislative Session, 2016 Legislative Session, 2020 First Extraordinary Session, 2027 Regular Session, 8017 First Extraordinary Session

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (CO_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**PASS** (blocking) — all 1 media_type(s) seen have an extractor entry: application/pdf

### Gate D

**PASS** (blocking) — dry scrape OK: 10 bill(s) in 318.2s
- wall clock: 318.2s, paced at 30 requests a minute
- objects written: 10
- sample: 10 bill(s) and 149 vote event(s) (159 objects); stopped by: bill limit (limits: 10 bills, 200 objects)
- avg per-bill latency: 31.82s
- pages: 5 GET(s) made for 5 URL(s) asked for, 5 saved, 0 skipped as over 40 MB; headers from the scraper's own module: Accept, Accept-Encoding, Accept-Language, Upgrade-Insecure-Requests, User-Agent; allowed hosts: content.leg.colorado.gov (also-host (named for this run)), leg.colorado.gov (sampled bill, declared site)
- pages: --also-host content.leg.colorado.gov: accepted for this run
- pages: https://content.leg.colorado.gov/sites/default/files/2023b-senate-cumulative-journal-accessible.pdf: status 200, size 532338 bytes, type application/pdf, sha256 cb8fd6ad3ad6fbaddc606bb37e8c6bf360aea3a982347d48bdaa52e7fc06d0c0, saved as page_sites-default-files-2023b-senate-cumulative-journal-accessible-pdf.pdf
- pages: https://content.leg.colorado.gov/sites/default/files/2024b-senate-cumulative-journal-accessible.pdf: status 200, size 1362136 bytes, type application/pdf, sha256 2f65cf8f126fa8d553f8e4751cae0047165c727ae6694ccace271a2e5fd14f4d, saved as page_sites-default-files-2024b-senate-cumulative-journal-accessible-pdf.pdf
- pages: https://content.leg.colorado.gov/sites/default/files/2025b-senate-cumulative-journal-accessible.pdf: status 200, size 1175867 bytes, type application/pdf, sha256 f60b2c268cb52c4d1a999f8dee7a325e1373f22e59d9ab67640053fd98d0aadd, saved as page_sites-default-files-2025b-senate-cumulative-journal-accessible-pdf.pdf
- pages: https://content.leg.colorado.gov/sites/default/files/2020b-senate-cumulative-journal-accessible.pdf: status 200, size 420871 bytes, type application/pdf, sha256 b29bc52e19e2ee11e13f5012df074bb09b61e309ed4092607235dc4def21834c, saved as page_sites-default-files-2020b-senate-cumulative-journal-accessible-pdf.pdf
- pages: https://content.leg.colorado.gov/sites/default/files/2021-senate-final-status-sheet-accessible.pdf: status 200, size 1189141 bytes, type application/pdf, sha256 2fd237d430e7fad2d705c4bae9697602e28a65d151586097e40e4b930745a0fc, saved as page_sites-default-files-2021-senate-final-status-sheet-accessible-pdf.pdf

### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'co' block

### Gate F

**PASS** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): backward (10 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 2026A: 149 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: none. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
