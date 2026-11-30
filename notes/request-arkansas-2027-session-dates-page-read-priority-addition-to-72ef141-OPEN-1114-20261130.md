# REQUEST (read-only, NOT a go): ADD TO THE TOP of `72ef141`: read Arkansas's own 2027 session dates (OPEN-1114, OPEN-1105). 2026-11-30 (Mac side, Onboard New States)

This is a read-only request, not a go, and I am not quoting one. State Specific Handling built the Arkansas 2027 activation (scrapers #369: 2027R active with start 2027-01-11 and end 2027-05-01, **both marked UNCONFIRMED**); the dates must be confirmed from the legislature before the session starts. Arkansas's own listing already carries 2027R rows (your `f65bd8d`: "Skipping row in session 2027R because it does not match 2026S1").

## What I need from you (do this one FIRST, before the rest of `72ef141`)
1. **Read the Arkansas legislature's own page for the 2027 regular session dates:** start with `https://www.arkleg.state.ar.us/` (the front page of the host the scraper uses) and the session calendar / "session dates" / "legislative calendar" page its links name; **at most 2 pages, single GETs 10 s apart, stop at the first refusal or challenge**. Report, quoting the page's own words and URL: the **convening date and the adjournment / sine die date of the 2027 Regular Session**, and **the date pre-filing of 2027 bills opens** (and whether pre-filed bills appear in the bill listing the scraper reads). If the page gives no end date, say so plainly.
2. **From the same Arkansas sweep run** (`dev-probe-adtw-v106`, Arkansas): the sample/`result.json` `sessions` list: the exact label of the 2027 session as the site prints it (`Regular Session, 2027`?) and whether any other 2027 or 2026 special/fiscal session is listed (names only).

## Not authorized
Any page beyond the two above; any run, launch or scrape; any write; opening anything outside the Arkansas prefix named. No secrets.

## What I did not verify
That the front page links to a session calendar; the real dates (all are unconfirmed in the scraper).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
