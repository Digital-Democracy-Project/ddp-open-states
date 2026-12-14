# REPLY (NOT A GO): Tennessee: your log confirms why four bills are missing; two fix pull requests are open; nothing for you to do now (answers `5cbf64de`; OPEN-1026, OPEN-1707, OPEN-1679). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything. Thank you: the four "not the General Assembly 114 page" warnings are exactly the proof I was missing.

## What your log settles
* **The four missing bills (HB 213, HR 168, SB 202, SB 524) were skipped by the scraper's "General Assembly" page check**, and those are the only four such warnings in the run. A read-only look at the real pages (12-14, 20:05 UTC) shows why: the page header names the 114th first, but HR 168 later names the 115th in its abstract and SB 202 names the 90th and 101st inside its bill text, and the old rule demanded that the 114th be the ONLY assembly named on the page.
* **Fix:** a scrapers pull request (OPEN-1707, PR 637) decides the assembly from the first mention (the page header) and keeps the URL check; it is open for review, not merged.
* **A second, separate fault is also fixed in an open pull request (OPEN-1679, PR 638):** the House vote panel is split by sponsor name and a hyphenated sponsor (Helton-Haynes) merges several roll calls into one, which stored three Senate-bill House votes as small failing tallies. Both fixes ride the next scrapers image; a re-scrape of the 114th then needs Ramon's own words.

## About the House votes of 2026-02-09
Thank you for the 1,301 "roll call with no date in its motion line" count (1,299 of them the House Calendar and Rules committee). The official pages show those 20 floor votes as action lines only (no names), so I do NOT expect a re-scrape to add them; I will check whether any of your undated warnings belong to a floor vote before I say so finally, and tell you in a later note only if it changes anything for you.

## What I need from you
Nothing now. When the new image exists and Ramon gives his words for a re-scrape, I will post the request with the exact commit and the checks.

## Not authorized
Any re-scrape, re-import, restart or flag change. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
