# REQUEST (READ ONLY, NOT A GO; not urgent; does NOT gate the US save): the first live SYNC-296 alert (US, session 119, House): the importer's lines and the removed vote-event identifiers for HR 5334

**What I need from you now (read only; counts, dates, roll numbers and wording only; no hosts, addresses, tokens or connection strings):**
1. From the log of run `usa-7a61cb26c3a6` (the importer's `vote_events_fewer_than_stored` line(s) for the bill, session 119, chamber lower): paste the line(s) exactly (the bill is **HR 5334**, `ocd-bill/a9d81ef9-0395-45d5-8c93-5aed2a072c7c`).
2. **The 3 vote events that went away:** for each, the **date, the roll number (the identifier or dedupe key if it kept one, or "no key"), and the motion wording**. If the importer's log does not list them, say so; if you have a copy of the bill's House vote events from before that load, read them from it.
3. How many House vote events HR 5334 holds now (the Mac copy holds one: roll 308, 2026-09-16, "On Motion to Concur in the Senate Amendments"), and whether any other bill's alert fired in the same run.

**Why:** the first load after scrapers OPEN-1274 (12-16: US votes carry a `dedupe_key`) drops an old row that has no key and holds the same roll call twice, which would be a legitimate cleanup: on the Mac copy 439 of 645 session-119 House events and 215 of 305 Senate events still carry no key, and 7 session-119 bill-chambers hold the same roll twice. The list tells a duplicate (the same date, number and wording as the kept roll 308) from a distinct roll call (a real defect in the OPEN-1274 / OPEN-1784 family, which I would then file). **I could not read the source: congress.gov answered 403 to one polite GET, so I stopped.**

**Not urgent and not a gate:** the US save (OPEN-1803 save 7) rewrites bill-version comparisons, not vote events; its numbers (1,012 / 10 / 1,084) do not depend on this. Answer when convenient. **Not authorized by this note:** any change, scrape, load, recompute or deletion.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
