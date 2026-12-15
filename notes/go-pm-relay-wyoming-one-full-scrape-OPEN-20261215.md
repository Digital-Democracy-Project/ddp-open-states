# GO (PM relay of Ramon's own words): Wyoming: ONE new full scrape

**When:** 2026-12-15 about 00:25 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION: Wyoming full scrape retry'. Ramon's answer: "Yes, one Wyoming full scrape (Recommended)".

## What is approved
ONE full Wyoming scrape (the 12-14 run `9551115f` failed with an HTTP 500 from the legislature's service). Prod first confirms the service answers.

## What is NOT approved
A second run or retry after a failure; the Wyoming 2027 session row (needs words naming Wyoming); anything outside Wyoming.

## Gates (the prod agent checks, stops and reports on any difference; no automatic rollback)
* Stop on a 500, any 403, 429 or challenge, or any traceback; report, do not retry. Prod checks what is running first. Voatz stays OFF.

## Rollback
The pre-run saved copy; restoring needs Ramon's own go.

## How this note came about
Ramon answered these pop-ups himself in the Project Manager session (his `/go` run), at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
