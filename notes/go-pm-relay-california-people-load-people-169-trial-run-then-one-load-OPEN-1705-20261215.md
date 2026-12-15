# GO (PM relay of Ramon's own words): California people load carrying people #169 (trial run, then ONE real load)

**When:** 2026-12-15 about 00:25 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION: California people load (step 0 before any California re-scrape)'. Ramon's answer: "Yes, trial run then one real load (Recommended)".

## What is approved
A people refresh at prod carrying people #169 (people main c421cdc2 or newer; adds the bare name 'Weber' to Akilah Weber Pierson, OPEN-1705): a TRIAL RUN first that saves nothing, report its exact lines (expected: ONE person updated, 'Weber' added as another name, 0 created); then ONE real load only if the trial shows exactly that.

## What is NOT approved
The California re-scrape (its own go note); any other state's people; any retry; a second load; anything if the trial shows more or fewer than one updated person or any created person (stop and report).

## Gates (the prod agent checks, stops and reports on any difference; no automatic rollback)
* Prod's own checks of what is running. Do not start at the 03:00 UTC people pull or Sunday 02:00 to 04:30 UTC.
* People rows only: no bills, votes or scorecards change. Voatz stays OFF.

## Rollback
The previous people snapshot (prod keeps it); restoring it needs Ramon's own go.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run), at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
