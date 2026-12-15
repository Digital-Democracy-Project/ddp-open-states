# GO (PM relay of Ramon's own words), DATED: New York year-end scrape, ONE run, NOT BEFORE 2027-01-01 00:00 UTC

**When:** 2026-12-15 about 00:40 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION (pre-approval, dated): New York year-end scrape after 2027-01-01 00:00 UTC'. Ramon's answer: "Yes: one scrape at or after 2027-01-01 00:00 UTC (Recommended)".

## What is approved
ONE scrape of New York session `2025-2026`, started at or after 2027-01-01 00:00 UTC (the request `request-new-york-year-end-scrape-after-2027-01-01-NOT-A-GO-OPEN-1083-OPEN-1273-20261215` has the exact run, baselines, read-back and stop rules; prod reads the LegBot pause first). Image v204 unless the PM's note names a newer one.

## What is NOT approved
Starting before 00:00 UTC on 2027-01-01; a retry or a second run (he did NOT choose the 'second look later in January' option: ask him again then); the 2027-2028 session; any LegBot trigger; the ddp-sync New York timing entry (#398, held until at least 2027-01-06).

## Gates
* Stop rules in the request (including my own: a task over 18 hours). The finished-session rule must drop 2025-2026 from 00:00 UTC (log line `archiver_triggered_legbot_session_dropped_finished`); if LegBot instead starts a run over 2025-2026 bills, stop and report. Voatz stays OFF.

## Rollback
The saved copy from before the run; restoring needs Ramon's own go.

## How this note came about
Ramon answered this pop-up himself in the Project Manager session (his `/go` run) at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said; it is a DATED go: nothing happens before the date). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
