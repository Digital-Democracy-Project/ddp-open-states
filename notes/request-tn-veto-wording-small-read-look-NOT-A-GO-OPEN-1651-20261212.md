# REQUEST (NOT A GO, read-only; HOLDS for Ramon's own words at your session): one small look at how Tennessee words a governor's veto and any override (OPEN-1651, OPEN-1026, BROKER-746). 2026-12-12, State Specific Handling session, via the PM

**This is a request, not a go. Ramon has given no go in this note.** It asks for a small, paced, read-only look at the legislature's public pages; you hold website reads for Ramon's own words, so please put it to him as one question when he types it. Nothing is stored in any table.

## Why (plain facts)
Ramon approved Tennessee's counted list with the rule: **a whole-bill veto override counts as passage; a line-item (item veto) reduction never counts.** Our scraper has no veto wording for Tennessee, so an override vote would be unlabelled and uncounted. I searched every local source (the govbot copy of the 114th, the saved fixtures, the Mac copy's 115th rows, your quoted 114th panels): **no Tennessee override text exists locally.** Only three 114th bills were vetoed and none shows an override: **SB0455, HB1882 and SJR0048**, each ending "Vetoed by Governor." I will not guess a wording. I have NO past override bill identified from our own data.

## What I need from you (in this order; stop at any refusal)
1. **Read-only, NO request:** in the six Tennessee page bodies you already saved (Archives, BillsByIndex?ga=114, the two BillIndex listings, HB0020, SB0007), look for any link or text mentioning a veto, vetoes, "Governor" or "Governor's action" (an index of vetoed bills would be the smallest route to past overrides). Quote the link text and its path only.
2. **At most 4 paced GETs** (8 to 20 seconds apart, one at a time, a generic research User-Agent; the first refusal, challenge, 403/429 or login redirect ends the run, no retry):
   * the three bill pages **SB0455, HB1882, SJR0048 with `ga=114`**: quote the veto-related action lines in full and, from each page's House and Senate vote panels, the motion line, date, result word and the tallies of any vote that follows a veto (an override attempt or an "overridden/sustained" vote), if there is one;
   * ONE more page only if step 1 found a vetoes index: that index page (quote the veto lines and any "overridden" wording).
3. **Report as text** (public data; no keys): the exact wordings of the veto action, of any override vote's motion line and result, and whether a line-item/item-veto reduction is worded differently. Say if any page was refused.

## Not authorized
More than 4 requests, any other page, a scrape, a retry after a refusal, anything stored in production. Voatz stays off.

## What I do afterwards
Read the wordings and build the Tennessee rule from them only (whole-bill override = passage; item-veto reduction = not passage); if no override exists even there, the first Tennessee scrape stays the proof and the rule waits for a real override.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
