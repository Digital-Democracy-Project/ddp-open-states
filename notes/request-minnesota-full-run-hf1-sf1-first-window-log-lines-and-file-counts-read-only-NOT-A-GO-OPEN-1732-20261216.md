# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): why the Minnesota full run `mn-5768b1ed3773` did not store HF 1 and SF 1 (OPEN-1732, OPEN-1028)

## What I need from you
Counts and log lines only; **first search your own earlier answers and notes** (your `f4579de3` has the closing line). From the run's own bill files (the manifest of the run `mn-5768b1ed3773`, 12-16 01:25 UTC, image v209) and its scraper task log:
1. **Are `HF 1` and `SF 1` among the run's bill files?** Look for identifier `HF1`, `HF0001` or `HF 1` (and the same for `SF`), or a source/detail URL ending `number=HF1` / `number=SF1`. Answer yes/no per bill. Also: **how many HF files and how many SF files** the run holds, and the **lowest and highest number** of each type.
2. **Log lines of the first list request per bill type** (House file and Senate file): quote every line that names a `bill=` range for the **first window** (expected `bill=0-501`), the **number of rows returned** for it, any `Total Bills Found` line, and any line saying **'dropped N ... listed twice'**. If the log holds no such lines, say 'no line'.
3. **Confirm the run passed no `bill_num_start`, `bill_num_end`, `bill_has_action_since` or `start` argument** (a plain full run, `mode: full`).
4. **What are the 712 extra files** (11,300 found against 10,588 stored bills): counts by kind (bill, vote_event, organization, other).

## Why
I checked the code: the pull request that fixes the first window (#642, merge commit `8b5dbd23`) **is** an ancestor of the v209 scrapers commit `2c94e283` (v209 carries it; my earlier statement that it did not was wrong either way: I had it the other way round earlier and then the Project Manager's build record said it came later; the git check settles it: it is in v209). The v209 code asks the site for `bill=0-501` first. The run did refresh the low numbers 2 to 499 (25 House files and 8 Senate files updated), so the first window returned rows, but **HF 1 and SF 1 still did not come back**. The most likely cause (not proven; nobody has run `bill=0-501` on the site) is the site's 500-row cap: a probe on 12-15 showed `bill=1-501` returning exactly 500 rows (2 to 501), and a window `0-501` holds 501 numbers, one over the cap. Your answers to items 1 and 2 decide where the cause is: if the window returned 500 rows without HF 1, the fix is a window rule in our Minnesota scraper; if HF 1 is in the files, the loss is at the loader.

## Not asked
No scrape or re-scrape, no load, no restart, no deletion, no recompute, no probe launch. No other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
