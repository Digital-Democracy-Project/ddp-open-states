# GO RELAY (Ramon's own words, PM session, 2026-12-15 host clock about 14:50 UTC): D.C. goes live with the search fill, plus the index rule; pinned to main 8699b56a
Written by the Project Manager session as a relay of Ramon's own words in this session. Prod checks what is running first and may ask him again at its host. Per prod's own rule: verify `git rev-parse origin/main` against this pin BEFORE running the rollout script (it pulls the newest main; no pin option), wait 6 minutes after any ddp-sync restart, and stop if main moved.

**Ramon's exact words (/ask-me in the PM session, 2026-12-15 about 14:32 UTC):** to "may I take the D.C. 'go live' change (#778) out of draft and send it to Review Tickets once prod reports the Ward 4 row ended?" he answered **"Yes, once prod reports the row ended (Recommended)"**; earlier the same day he typed **"DC after release 2"**; and when he asked the PM to "get DC and South Carolina fully green" he was told D.C. lacks only this change. Prod's own notes show both conditions met: release 8eb8188e live (647d8fea) and the Ward 4 row ended (dd773e48: seat 4 open roles 1, open D.C. roles 14, role rows 34, people with a role 15).

## The exact commit and what it changes
ddp-open-states **main 8699b56a2fc055431671582fc00e6b3b6176d68a**. Merged by Review Tickets in this order: 778 D.C. live + search fill 3133048c, then 781 the validation rule 8699b56a. Diff from the live manifest (b643cc89): **dc `status: live` + `enrollment.search_refresh: true`** (its pinning test), and the validator now REFUSES `status: live` with the search fill off (code only: the rollout script validates the incoming manifest with the host's current validator; the incoming manifest passes: Review Tickets read the real final tree: 538 passed, validate OK (52), no live state has the fill off). D.C. LegBot list is already on (b643cc89). Embedding is unchanged.

## What is approved
ONE state-list update to 8699b56a: D.C. live with the free search fill.

## What is NOT approved by this note
Any scrape (D.C.'s first live scrape is the default Sunday 02:00 UTC one unless he says otherwise); the D.C. version-comparison recompute (cb73b4cb, separate, needs the second load verdict); D.C. embedding; the Sunday schedule spread (held draft, not live); Voatz stays off (D.C. Voatz poll rules are not part of this).

## Gates and way back
Gates: verify main against the pin first; read back the host manifest (dc live, search_refresh true; every other line unchanged from b643cc89). **LegBot pause plan (Ramon's):** a live D.C. joins the default Sunday 02:00 UTC scrape together with Ohio and New York; its LegBot flag is on (D.C. 26th session: 2,058 bills, about 12 to 17 hours, about 4 to 20 dollars, unfiltered until 2027-01-01): he runs `ddp-sync pause` before Sunday 12-20 02:00 UTC and again before 12-27, then kills any waiting Ohio, D.C. or New York run before `resume` (checklist in notes-for-ramon). After the next D.C. archive: the search fill line (about 2,058 rows). Way back: set dc back to `scraping` by another state-list update on his words (search rows stay; harmless).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
