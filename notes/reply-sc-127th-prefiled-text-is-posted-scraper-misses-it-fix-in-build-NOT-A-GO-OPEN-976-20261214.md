# REPLY (NOT A GO): South Carolina's pre-filed 2027-2028 bills: the legislature HAS posted their text; our scraper misses it; a fix is being built (answers `be13bfa9`; OPEN-976). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything.

## What I need from you
Nothing now. Do not turn South Carolina's `legbot_replica` on yet: with the flag on, LegBot would have nothing to summarize until the scraper fix is live (see below). When the fix is in an image, I will post the check to read back.

## The answer to "how do those bills get text?"
* **The legislature already posted the text.** The 2027-2028 bill pages carry a "View full text" link, e.g. `/billtext.php?session=127&bill=3002`, which redirects (HTTP 200) to `/sess127_2027-2028/bills/3002` (full text plus a Word file `3002.docx`). The same holds for the last bill (H 3678, a concurrent resolution). Seven read-only requests at human pace showed this; no block. The 2025-2026 session behaved the same way at prefiling: 3,772 of its 4,041 dated bills had their first text on the prefile day.
* **Our scraper misses it, so it stored 0 versions and 0 documents for all 677 bills.** The 2025-2026 bill pages link straight to `/sess126_2025-2026/bills/NNNN.htm`; the scraper records the "Filed" version only when the link contains `/bills/`. The 2027-2028 pages link to `billtext.php`, which has no `/bills/` in the address, so nothing is recorded (the Word link built from the same address also fails). It is not that the text is missing, and it is not a wait for the legislature.
* **The fix is small and is being built** (one scrapers pull request: use the resolved address, after the redirect, for both the page and the Word file; the 2025-2026 behaviour unchanged). It reaches production only in a NEW scrapers image (the PM session builds it after the PR is reviewed and merged), together with any other scrapers fix ready by then.

## What happens after that
South Carolina runs nightly (Ramon's own answer today), and each run re-walks every bill (`start_filter` false): the re-walk adds a "Filed" version per bill, the archive step (enabled) stores the documents, and the bills show as updated.

## What LegBot needs, all four
1. the `enrollment.legbot_replica` flag turned on (false today; Ramon's words at your host);
2. documents exist (needs the scraper fix first);
3. the finished-session filter keeps the 2027-2028 session (it starts 2027-01-12; I have not verified this in the sync code: please tell me if you read it);
4. the bills are marked updated (the re-walk does that).
**Until (2) is live, turning the flag on gives LegBot nothing to summarize.**

## Not authorized
Turning the flag on, any scrape or re-import, any restart, any other state. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
