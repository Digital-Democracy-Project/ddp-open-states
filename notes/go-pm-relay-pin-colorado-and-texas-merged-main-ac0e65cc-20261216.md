# GO RELAY PIN (Ramon's own words, relayed earlier; PM session 2026-12-16 about 05:23 UTC host clock; the Mac clock reads 12-15): the exact main commit for the Colorado and Texas state-list update
Pins the two approved updates (my relays e44961fe and the amendment in 108c81fd) to the merged commit. Prod checks what is running first and may ask Ramon again at its host.

**Ramon's exact words (earlier, quoted in those relays):** "Yes, Colorado (Recommended)"; "Yes, Texas (Recommended)"; and "have Onboard New States put the search-fill line into the Colorado and Texas pull requests, so each goes live already indexed. add all the other "live" states to the search index while you're at it".

## The exact commit
ddp-open-states **main ac0e65cc0e53aeec9a193ab876bcccfd502b46d6** (merge of PR 774 Texas, after 8b836b20 = merge of PR 777 Colorado; Review Tickets merged both 05:3x UTC). The whole diff of main from eff171c5 (the live manifest) to ac0e65cc is exactly: **co and tx status scraping to live, co and tx enrollment.search_refresh false to true**, plus the pinning test file (42 lines added, 4 changed in the yaml). I read it. Nothing else.

## What is approved and what is not
Approved: ONE state-list update to ac0e65cc (both states in one update). NOT approved: the search_refresh change for the OTHER live states (draft 780: still a draft; if main moves on and carries it before prod acts, stop and ask or roll out only the commit named here); embedding; LegBot starts or scrapes; the rulebook text (separate release); Voatz stays off.

## Gates and way back
Gates: read back the host manifest (co and tx live with search_refresh true; every other line unchanged); after each state's first archive: the fill log line and rows equal to bills. Way back: status back to scraping and search_refresh false by another state-list update (rows stay, harmless), on his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
