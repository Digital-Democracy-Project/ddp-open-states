# REQUEST (read-only, not a GO): Alaska's official session dates from the legislature's own pages (OPEN-1156). 2026-12-01 (Mac side, State Specific Handling)

Alaska is held on this for its first import. The scraper stores the 34th Legislature (2025-2026) as ending 2025-05-21 (the first year only), but the sample has votes dated 2026-05-16 and 2026-05-20 in the same session; the 32nd (2021-2022) is stored as ending 2021-04-19 (also the first year only). Rule (Ramon, 11-22): store the legislature's official close, not a guess. No date can be written without a source, and the saved samples hold only vote dates (a lower bound, not the close). Nothing written, nothing launched.

## What I need from you (a small, capped, read-only fetch from the Fargate side, or from pages you already hold)
Alaska is paused for reads (11-29), so this is one small read, GET only, 1 s apart, at most 8 requests, stop at the first 403, 429 or challenge and say so, nothing saved but the dates. From the legislature's own pages (akleg.gov: the session information / legislative calendar / archive pages; name the URL you used for each fact), for the **31st, 32nd, 33rd and 34th Legislatures**:
1. The date each **regular session convened** and **adjourned** (first and second regular session of each Legislature).
2. Any **special session** inside each (convene and adjourn), and for the 34th whether the second regular session has adjourned yet (today 2026-12-01).
Paste dates only, with the page address for each; no page text.

## What each answer tells me
Each Alaska session's `start_date` / `end_date` is set to the legislature's own (the two-year Legislature runs from its first convening to its last adjournment); special sessions are kept separate (Ramon, 11-21). The importer reads the session window to match members (a member who started after the stored end is excluded), so a too-early end is a real defect, and a placeholder only widens.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read beyond the cap above; any other state; any manifest, release or rollout.

Tickets: OPEN-1156 (blocks OPEN-978); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
