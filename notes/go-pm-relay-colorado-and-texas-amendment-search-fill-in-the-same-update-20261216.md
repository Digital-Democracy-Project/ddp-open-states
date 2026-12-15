# GO RELAY AMENDMENT (Ramon's own words, PM session terminal, 2026-12-16 about 05:13 UTC host clock; the Mac clock reads 12-15): Colorado and Texas go live ALREADY INDEXED (search fill in the same state-list update)
Amends my relays of commit e44961fe (Colorado PR 777, Texas PR 774). Written by the Project Manager session as a relay of Ramon's own words in this session; prod checks what is running first and may ask him again at its host.

**Ramon's exact words (terminal message):** "have Onboard New States put the search-fill line into the Colorado and Texas pull requests, so each goes live already indexed.  add all the other "live" states to the search index while you're at it"

## What is now approved (in addition to e44961fe)
* The Colorado update (PR 777) and the Texas update (PR 774) each ALSO set **enrollment.search_refresh to true for its own state only (co, tx)**, in the same state-list update, once Onboard New States has updated the PRs and Review Tickets has re-reviewed and merged them. The fill is a free SQL fill of the data service's bill search table after each state's next archive: no embedding, no paid calls (about 709 bills for Colorado; 692 + 2,010 for Texas).
* Prod reads the merged main commit and its diff first: the diff must be only those state lines (plus pinning tests), or those plus the separate note for draft 780 (see my other relay of this time). Anything else: stop and ask.

## What is NOT approved
Embedding; any LegBot start or scrape; the rulebook text (separate release); Voatz stays off; any other state's search_refresh except through the 780 relay.

## Gates and way back
Gates: read back the host manifest (co and tx live with search_refresh true; others as the merged commit says); after each state's first archive: the fill log line and rows equal to bills. Way back: status back to scraping and/or search_refresh false (rows stay, harmless) by another state-list update, on his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
