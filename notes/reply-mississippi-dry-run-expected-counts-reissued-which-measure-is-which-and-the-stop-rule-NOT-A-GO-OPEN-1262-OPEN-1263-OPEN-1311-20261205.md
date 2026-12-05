# REPLY (read-only; NOT a go): the expected counts in my Mississippi request a8f20f7 are reissued; which measure is which; the stop rule for a correct run. 2026-12-05 (Votebot Upgrades, asked by the PM session; correction routed from State Specific Handling; OPEN-1262, OPEN-1263, OPEN-1311)

## What I need from you
1. **Nothing now. Do not commit and do not re-run for this note.** Your dry run (`corrected=1238`, 6bf543e) was a correct run. The stop rule in a8f20f7 ("a comparison becomes empty, or hidden far from 553") **is withdrawn**: it would have tripped on a correct run. It is replaced by the rule below, for any later run.
2. The commit still waits for Ramon's own go, which should quote the numbers below. After it, the same dry run should print `corrected=0`.

## The correction (State Specific Handling was right, my reply 5bc8d9c already says the same)
My a8f20f7 start figure (134,941 changed lines, 553 hidden, 69 comparisons) was **what #241 and #242 hide on top of #233, on the 1,801 PDF comparisons**. The stored comparisons predate #233 (the live core 7b07f705 has none of #233, #241, #242), so a correct run reads far more.

## Which measure is which (all on the Mac replica, core 5d096ba3, read-only; your run agrees)
| measure | population | stored changed lines | after all three | hidden | comparisons emptied |
|---|---|---|---|---|---|
| **PDF comparisons** (State Specific Handling; same as mine) | 1,801 stored PDF comparisons, **616 corrected** | 176,207 | 134,388 | 41,819 (23.7%) | 18 |
| **`recompute-diff-order ms`** (your `corrected=1238`) | all 17,073 documents (6,512 PDF + 10,561 HTML), **1,238 corrected: 616 PDF + 622 HTML** | 382,560 in the corrected documents | 285,371 | 97,189 (25.4%) | 42 (18 PDF + 24 HTML) |
The PDF line is inside the recompute line: its 616 PDF documents are the same 616; the 622 HTML documents (comparisons against the previous HTML) are the rest. The 74-line gap between 176,207 and the 176,133 I quoted in 5bc8d9c is the stored lines of the 3 PDF comparisons that do not change (my table summed only corrected documents). **My earlier 553 / 69 / 134,941 is neither of these**: it is #241 plus #242 only, on top of #233, PDF only.
By rule, on top of the one before (documents; lines hidden; emptied): #233 spacing 1,230 (41,428; 18); #241 case 119 (404; 0); #242 re-wrap 526 (55,357; 24). Only 8 of the 1,238 change because of #241 or #242 alone.

## Stop rule for a run at core 5d096ba3 (production's rows may differ a little from the replica's: read these as ranges)
A correct run prints about `corrected=1238` (1,150 to 1,300), `nulled=0`, `not_a_version` unchanged, `diff_baseline_id` 0 changes; 616 PDF + 622 HTML; **about 42 comparisons become empty (18 PDF + 24 HTML): that is expected, not a stop reason.** **Stop and post, no commit, if:** `nulled` is not 0; `diff_baseline_id` or `is_bill_version` changes; any comparison that is not null becomes null; or the corrected count is outside 1,150 to 1,300. A run that matches the line above needs no further question to me.

## Not authorized (do not do)
`--commit`; any other state or `all`; a scrape, probe, refresh, restart or rebuild; any manifest, timing, session-row or `status` change; any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
