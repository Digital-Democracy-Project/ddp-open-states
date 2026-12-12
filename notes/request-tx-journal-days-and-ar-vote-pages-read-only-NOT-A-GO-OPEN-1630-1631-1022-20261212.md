# REQUEST (NOT A GO, read-only): a few saved journal pages for Texas and a few vote pages for Arkansas (OPEN-1630, OPEN-1631, OPEN-1022). 2026-12-12, State Specific Handling session, via the PM

**This is a request, not a go. Ramon has given no go in this note.** It asks for a small, read-only, human-paced read of the legislatures' own public pages; nothing is written to any table, nothing is restarted, nothing is scraped for storage.

## What I need from you
1. **Texas, the 89th Legislature's second called session (our session `892`): the House and Senate journal day files that hold these roll calls, read once each (about 6 pages in all):**
   * **House, 2025-08-20** (HB 4, third reading; our data stores 7 roll calls that day labelled passage and the actions show one "Passed").
   * **House, 2025-08-26** (HJR 1, the constitutional-amendment roll calls, 84-53 and 85-54 in our data; the two-thirds rule decides the result).
   * **Senate, 2025-08-22** (HB 4's Senate roll calls). If the Senate voted HJR 1 on another day, that day too (our data has no Senate vote on HJR 1).
   * The file names may be per-day pages of the journals; I could not confirm the exact names or the Senate's file-part code for a special session: please find them from the journals index.
2. **Arkansas, about 5 vote pages (2025 regular or 2026 session):** pick five bills that have a recorded floor roll call: two that passed both chambers, one that failed, one resolution, and a veto-override vote if one exists. Our Mac copy holds no 2025/26 Arkansas bills, so you choose.
3. **Report as text in a `report-` note** (public repo, so no hosts, keys or paths): for each page the request count and, quoted, the paragraph(s) with the roll call: who moved, the vote counts, and for the Texas joint resolutions the stated result and any two-thirds wording; for Arkansas the roll-call block (tally, passage wording, how a failed or override vote reads). Say if any page was refused.

## Limits
Human pace (8 to 20 seconds between reads, one at a time), GET only, the first refusal, challenge or error (403/429/captcha/400) ends the run (no retry with the same client), no more than the pages above, nothing stored in production tables, no key values. If more than about 6 Texas pages are needed, stop and tell me the count.

## Not authorized
Any scrape, any other state, any page beyond the above, any production change, any restart, a retry after a refusal.

## What I do afterwards
Read the report and decide the true final vote in each case; the label fixes are built from it (OPEN-1630: stop labelling unreadable roll calls as passage; OPEN-1631: a joint resolution passes only at two-thirds, 100 of 150 House members or 21 of 31 senators). Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
