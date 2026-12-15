# GO (PM relay of Ramon's own words): California session 20252026 (and Special Session 1): ONE re-scrape on image v204, after the people load has closed

**When:** 2026-12-15 about 00:25 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION: California 2025-26 re-scrape on the v204 image (after the people load)'. Ramon's answer: "Yes, one California re-scrape after the people load (Recommended)".

## What is approved
ONE trigger `?sessions=20252026` on image v204 (scrapers db526793, core 7cb0a21e; the request `1d42cd9` Part 2B has the exact run and stop rules). It starts ONLY after the people-load go note's load has closed with its expected lines.

## What is NOT approved
A full run; a retry; a second trigger; Colorado, Tennessee or Ohio (their own notes); touching 20272028; any LegBot step (California LegBot stays off).

## Gates (the prod agent checks, stops and reports on any difference; no automatic rollback)
* Stop rules: wrong image line (not v204 / revision 91); any 403, 429, challenge or non-200 download; any traceback; fewer than 4,800 bills or 20,000 vote events; any change to 20272028; fingerprint changed; counted not 4,946 (expected counted 4,938 to 4,946); the 13 voters still unmatched; an archive error; a 409.
* Avoid 12:00 UTC on nightly days and Sunday 02:00 to 04:30 UTC. California is not live: nobody sees a change. Voatz stays OFF.

## Rollback
The pre-run saved copy of the 2025-26 data; restoring needs Ramon's own go.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run), at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
