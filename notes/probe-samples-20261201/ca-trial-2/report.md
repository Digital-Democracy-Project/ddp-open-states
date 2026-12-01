# Onboarding Probe — ca (California)

**Classification:** YELLOW
**Run at:** 2026-11-30T20:36:32.478530+00:00  |  **Wall clock:** 3.8s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ca/ca-trial-2/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ca --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 12 scraped session(s), 1 active |
| B | yes | PASS | module shape recorded |
| C | yes | PASS | all 2 media_type(s) seen have an extractor entry: application/pdf, text/html |
| D | yes | PASS | dry scrape OK: 50 bill(s) in 2.9s |
| E | no | WARN | no motion_classification.yaml block for 'ca' yet |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | PASS | only one active session, so there is no other session to collide with |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 12 scraped session(s), 1 active
- active: 20252026
- site lists, our scraper's list lacks: none
- our list has, the site does not list: 19891990, 19891990 Special Session 1, 19911992, 19911992 Special Session 1, 19911992 Special Session 2, 19931994, 19931994 Special Session 1, 19951996, 19951996 Special Session 1, 19951996 Special Session 2, 19951996 Special Session 3, 19951996 Special Session 4, 19971998, 19971998 Special Session 1, 19992000, 19992000 Special Session 1, 20012002, 20012002 Special Session 1, 20012002 Special Session 2, 20012002 Special Session 3, 20032004, 20032004 Special Session 1, 20032004 Special Session 2, 20032004 Special Session 3, 20032004 Special Session 4, 20032004 Special Session 5, 20052006, 20052006 Special Session 1, 20052006 Special Session 2, 20072008, 20072008 Special Session 1, 20072008 Special Session 2, 20072008 Special Session 3, 20072008 Special Session 4, 20092010, 20092010 Special Session 1, 20092010 Special Session 2, 20092010 Special Session 3, 20092010 Special Session 4, 20092010 Special Session 5, 20092010 Special Session 6, 20092010 Special Session 7, 20092010 Special Session 8, 20112012, 20112012 Special Session 1, 20132014, 20132014 Special Session 1, 20132014 Special Session 2, 20152016 Special Session 1, 20152016 Special Session 2, 2017-2018, 2019-2020, 2021-2022, 2023-2024, 20232024 Special Session 1, 20232024 Special Session 2, 2025-2026, 20252026 Special Session 1

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (CA_SCRAPELIB_RPM not set) -- platform default applies
- credential env-var references found in source: MYSQL_HOST, MYSQL_PASSWORD, MYSQL_USER (present: MYSQL_HOST, MYSQL_PASSWORD, MYSQL_USER; absent: none)

### Gate C

**PASS** (blocking) — all 2 media_type(s) seen have an extractor entry: application/pdf, text/html

### Gate D

**PASS** (blocking) — dry scrape OK: 50 bill(s) in 2.9s
- wall clock: 2.9s
- objects written: 50
- sample: 50 bill(s) and 236 vote event(s) (286 objects); stopped by: bill limit (limits: 50 bills, 500 objects)
- avg per-bill latency: 0.06s
- warnings/errors logged during scrape: Failed to extract committee abbr from 'Re-referred to Com. on  Budget pursuant to Assembly Rule 97.'.
Failed to extract committee abbr from 'Referred to Com. on  P., D.T., & C.P.'.
Failed to extract committee abbr from "From committee with author's amendments. Read second time and amended. Re-referred to Com. on  P., D.T., & C.P.".
Failed to extract committee abbr from "From committee with author's amendments. Read second time and amended. Re-referred to Com. on  E.M.".
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  HOUSING. (Ayes  5. Noes  2. Page 3903.) (April  15). Re-referred to Com. on  HOUSING.'.
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  U. & E. with recommendation: To consent calendar. (Ayes 13. Noes  0.) (June  8). Re-referred to Com. on  U. & E.'.
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  P., D.T., & C.P. (Ayes 13. Noes  3. Page 3842.) (April  13). Re-referred to Com. on  P., D.T., & C.P.'.
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  P., D.T., & C.P. (Ayes  9. Noes  3. Page 3873.) (April  14). Re-referred to Com. on  P., D.T., & C.P.'.
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  HOUSING. (Ayes  5. Noes  2. Page 3904.) (April  15). Re-referred to Com. on  HOUSING.'.
Failed to extract committee abbr from 'Referred to Com. on  E.M.'.
Failed to extract committee abbr from "From committee with author's amendments. Read second time and amended. Re-referred to Com. on  E.M.".
Failed to extract committee abbr from "From committee with author's amendments. Read second time and amended. Re-referred to Com. on  E.M.".
Failed to extract committee abbr from 'From committee: Do pass and re-refer to Com. on  E.D., G., & H.I. (Ayes  6. Noes  1.) (June  16). Re-referred to Com. on  E.D., G., & H.I.'.

### Gate E

**WARN** (advisory) — no motion_classification.yaml block for 'ca' yet

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**PASS** (blocking) — only one active session, so there is no other session to collide with
- probed session 20252026: 236 vote event file(s)

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

Needs scoped code work before progressing: blocking gate(s) none, advisory gate(s) needing attention: ['E']. File templated tickets per RUNBOOK.md §5 Stage 1, copying the AC structure from the matching solved OPEN ticket named in each gate's detail above.
