# GO RELAY (Ramon's own words, PM session terminal, 2026-12-16 about 05:13 UTC host clock; the Mac clock reads 12-15): search fill ON for every other LIVE state (draft PR 780, as widened)
Written by the Project Manager session as a relay of Ramon's own words in this session; prod checks what is running first and may ask him again at its host.

**Ramon's exact words (terminal message):** "have Onboard New States put the search-fill line into the Colorado and Texas pull requests, so each goes live already indexed.  add all the other "live" states to the search index while you're at it"

## What is approved
* ONE state-list update that sets **enrollment.search_refresh to true** for every OTHER state that is status live with it false, exactly the change of ddp-open-states PR 780 once Onboard New States has widened it (read-only prod facts: 19 live states had it false: ga ok mt sc ia il md ks ak wv in mn nj nh ct de ar vt wi; Colorado and Texas ride their own PRs; South Dakota is already true). After Review Tickets has merged it (after PRs 777 and 774). The fill: after each state's next archive, one SQL upsert into the bill search table; no embedding, no paid calls; prod measured about 38,974 bills missing for the first eight states (KS 1,483; IN 935; NH 1,387; CT 1,283; NJ 11,736; MT 7,992; VT 1,719; IL 12,439), no stale rows; a few minutes expected, not measured.
* Prod reads the merged main commit and its diff first: only search_refresh lines for live states (plus the pinning tests and the 777/774 lines if rolled out together). Anything else: stop and ask.

## What is NOT approved
Embedding; any non-live state's search_refresh; any scrape or LegBot start; Voatz stays off.

## Gates and way back
Gates: read back the host manifest after the update (each listed state true, others unchanged); after each state's first archive: the fill log line and rows equal to bills. South Dakota fills at its next archive (no archive since its enrolment). Way back: set the flags false again (rows stay, harmless), on his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
