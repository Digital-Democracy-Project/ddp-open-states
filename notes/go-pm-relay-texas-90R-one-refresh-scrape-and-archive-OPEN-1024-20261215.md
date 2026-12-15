# GO (PM relay of Ramon's own words): Texas session 90R: ONE refresh scrape and archive (LegBot is already on for Texas)

**When:** 2026-12-15 about 00:25 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION: Texas refresh scrape of the 90th session (LegBot is already on for Texas)'. Ramon's answer: "Yes, one Texas 90R refresh (Recommended)".

## What is approved
ONE scrape and archive of Texas session 90R only, on image v204, per the State Specific Handling kit `texas-90R-first-scrape-request-kit` (about 44 minutes scrape and load, about 2 minutes archive). After it, report whether the LegBot hand-off fired (`archiver_triggered_legbot_no_sessions_touched` or a run started).

## What is NOT approved
89R / 891 / 892 (Texas 89R is left out); a full run; a retry; manually calling the bill-artifact trigger (not authorized); any change to the LegBot pause.

## Gates (the prod agent checks, stops and reports on any difference; no automatic rollback)
* Prod's own checks (nothing in flight for Texas; first `scraper image:` line v204). Avoid starting at 12:00 UTC on nightly days.
* If LegBot starts it takes 12 to 16 hours of the Mac's local model time, 0 paid calls, no automatic stop sign (Ramon decided so for New Jersey; he can pause or kill from the Mac). Voatz stays OFF.

## Rollback
The scrape is additive; any LegBot output can be deleted on his word.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run), at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
