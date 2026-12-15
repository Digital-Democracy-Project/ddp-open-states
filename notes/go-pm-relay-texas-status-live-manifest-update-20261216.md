# GO RELAY (Ramon's own words, PM session /go pop-up, 2026-12-16 about 05:10 UTC host clock; the Mac clock reads 12-15): Texas status live in the state list (PR #774)
Written by the Project Manager session as a relay of a step Ramon approved himself in this session. Prod checks what is running first and, per its own rule, may ask him again at its host.

**Ramon's exact words (pop-up answer):** "Yes, Texas (Recommended)"

## What is approved
* ONE state-list (manifest) update that sets **tx** status to **live**, exactly the change of ddp-open-states PR #774, AFTER Review Tickets has merged it. Texas: status scraping to live (draft 774 also carries a pinning test); the Texas LegBot run in progress on the Mac is not affected.
* The exact main commit to roll out is the one Review Tickets' merge produces (the merge note names it): prod reads that commit and its diff first; the diff must be only this one state line (plus the pinning test file if the PR has one). If the main commit carries ANY other manifest change not yet approved (for example the search-refresh enrolment in draft #780, which is NOT approved), stop and ask.

## What is NOT approved
Any other state; any search_refresh or embedding enrolment; any LegBot start or scrape; any scorecard or broker change (the rulebook text is a separate release); Voatz stays off.

## Gates and way back
Gates: read back the host manifest after the update (the state shows live, every other state unchanged). Way back: a one-line change back to scraping and another state-list update, on Ramon's words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
