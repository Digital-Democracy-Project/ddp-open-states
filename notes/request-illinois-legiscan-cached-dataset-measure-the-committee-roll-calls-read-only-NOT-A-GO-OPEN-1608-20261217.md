# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved, loaded or fetched): measure the Illinois committee roll calls in the cached LegiScan dataset (OPEN-1608)

## What I need from you
**No LegiScan call, no new download, no key use, no write.** Read only the **already cached dataset file** that the Illinois run saved (the weekly bulk dataset zip in the Illinois cache area of the production archive; your `5c7a2b3`/`fc54977` notes name it: dataset date 2026-12-06, saved 12-11, about 38 MB). **First search your own earlier output:** the 12-11 floor match report already read this file; I now need the same kind of read for the COMMITTEE roll calls, which were never measured. Counts only; no member names; no text.
1. **File facts:** the object's last-modified time, size, and the dataset date inside it (so I know how fresh it is). Is there a newer copy than 12-11? (just say yes/no and the date; do not fetch anything).
2. **Committee roll calls in the 104th General Assembly:** total roll calls in the file for the 104th, how many are **committee** roll calls (the loader's `is_committee()` test, or the roll call's committee/organisation field), and how many of those carry **per-person votes** (names/ids present) vs counts only. Break the committee ones down by chamber.
3. **Quality, the same tests the floor votes failed (12-11):** among the committee roll calls: how many are **duplicates** (the same bill, chamber, committee, date and counts listed under two roll call ids, like HB 3393 Senate Criminal Law 1724142 / 1724143); how many have a **date one day off** from the date on our stored bill action for the same hearing (if you can match; else say not matchable); how many have counts that disagree with their own per-person votes.
4. **Match against our stored data (read-only SQL on the production data service, counts only):** for the committee roll calls, how many pair with one of **our stored Illinois vote events** by bill + chamber + date + equal counts (our floor events: 2,882 stored); how many pair with none (these would be new). If our data service holds no committee events (as I expect), say so and give 0.
5. **Resolution to our people:** of the per-person votes on committee roll calls, how many voter ids/names resolve to one of our Illinois people records by the same matching your 12-11 report used for floor votes (the 92.8% figure): give the same percentage for committee votes.
6. **If any of this needs a tool you do not have, say which part and stop; do not build one.**

## Why
Ramon chose to use LegiScan's Illinois data for the committee roll calls (12-17), then asked about the gaps found in the 12-11 floor report (matched 2,191; count differs 55; date differs 95; ambiguous 167 + 167; roll calls without an event 17; 423 "no LegiScan roll call" lines; names for 92.8% of passage votes). The committee set was never measured, and this Mac has no copy of the file. His 12-08 rule D2 says LegiScan only supplies NAMES for votes our own pages already gave us as counts; using it for committee roll calls revisits that rule, so he decides on real numbers. The proposed loader would sit in the scrapers fork next to the existing Illinois LegiScan reader (committee-only, never labelled passage, key from LegiScan's own roll call id, kill switch off by default); nothing is built before the numbers.

## Not asked
No scrape, load, rollout, restart, or key use; no other state; no download from LegiScan; no write. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
