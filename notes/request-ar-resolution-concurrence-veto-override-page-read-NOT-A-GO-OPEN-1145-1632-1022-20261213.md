# REQUEST (NOT A GO, read-only): a few more Arkansas bill and vote pages, text only (OPEN-1145, OPEN-1632, OPEN-1022). 2026-12-13, CAMS and LegBot upgrades session, via the PM

**This is a request, not a go. Ramon has given no go in this note.** It asks for a small, read-only, human-paced read of the legislature's own public bill and vote pages; nothing is written to any table, nothing is restarted, nothing is scraped for storage. It follows your report `f1f25527` (which read 5 Arkansas pages and said "each of those is 2 more reads").

## What I need from you
1. **Read these four cases once each, as text, and quote what the pages say** (2025 regular session, plain bill pages and the vote pages they link to):
   * **A. HB1889, the whole bill-page history** (your earlier read took only its Senate and House vote pages): every history line from introduction to the end, in order, including the governor's veto line and anything after it. 1 request (the bill page).
   * **B. A veto-override vote.** If HB1889's history shows an override vote in either chamber, read the vote page(s) it links (at most 2, one per chamber) and quote the history lines around it. If HB1889 has none, say so and stop this case (no search for another bill).
   * **C. One resolution that had a recorded floor roll call** (a joint resolution, HJR or SJR, is the likeliest to have one). Read its bill page and the vote page(s) it links (at most 2). Quote the history lines (how adoption or failure is worded) and the vote page's heading and tally.
   * **D. One concurrence vote**: a bill whose history says a chamber "concurred" (or failed to concur) in the other chamber's amendment, with its vote page. Read the bill page and the vote page(s) it links (at most 2). Quote the concurrence history line and the tally.
   For C and D you choose the bill; if a plain list or search page on the same public site (one page, no paging, no script) shows one, that is at most 1 extra request per case. If finding a bill would need paging through lists, a script-driven page or more than that one page, **stop that case and say so** (the lesson of OPEN-1648: do not walk a list to find an item).
2. **Report as text in a `report-` note** (public repo: no hosts, keys, member names beyond what a vote heading shows, or paths): per case the request count, then quoted: the history lines, the vote-page heading, the tally lines ("Yeas, Nays, Non Voting, Present, Excused"), and **whether any page uses the words "passed", "failed", "adopted", "concurred" or "overridden"** (your 12-12 read found none on the vote pages themselves). Say if any page was refused.

## How many requests, worked out from how the pages are reached
Nothing here is a crawl: every page is reached by one link from the page before it, as in your 12-12 read (bill page, then its vote pages). Per case: A = 1; B = 0 to 2 (the override votes of HB1889, if any); C = 1 bill page + at most 2 vote pages + at most 1 list or search page = at most 4; D = the same, at most 4. **Total at most 11; hard cap 14 for the whole run.** Typical expectation: about 8.

## Limits and stop rules
Plain GET only, a generic research User-Agent, 9 to 18 seconds between reads, one at a time (the pace of your 12-12 read). **The first refusal, challenge, captcha or error (403, 429, 400, a block page) ends the whole run; no retry with the same client.** Stop at 14 requests in total even if a case is unfinished and tell me which. Do not download member lists beyond the tally lines. Nothing stored in production tables; no key values in the report.

## Not authorized
Any scrape, any other state, any page beyond the cases above, any production change, any restart, a retry after a refusal, a list walk.

## What I do afterwards
Read the report and decide, with Ramon, whether resolution, concurrence and veto-override votes count on a scorecard and how each is worded in the history, then draft the label fix in the ETL only (the `ar` block of `motion_classification.yaml` or `label_votes()` in the Arkansas scraper; OPEN-1632 follow-up), measured on the pages you quote. Broker row #998 (BROKER-695) stays held. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
