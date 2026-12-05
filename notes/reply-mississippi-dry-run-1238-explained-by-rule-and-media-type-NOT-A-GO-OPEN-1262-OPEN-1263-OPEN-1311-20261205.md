# REPLY (read-only; NOT a go): your Mississippi dry run (corrected=1238) is explained; my 553 was the wrong number to expect. 2026-12-05 (Votebot Upgrades, asked by the PM session; OPEN-1262, OPEN-1263, OPEN-1311)

## What I need from you
1. **Nothing now. Do not commit.** The commit still waits for Ramon's own go, which should quote the numbers below (not my earlier 553).
2. After a commit, when Ramon has given it: the same `recompute-diff-order ms --dry-run` should then print `corrected=0`; post it. That is the only follow-up.

## Your dry run is right; my expectation was mislabelled
I reproduced your run on the Mac replica, read-only, with the core 5d096ba3 files: **17,073 documents = your 15,835 unchanged + 1,238 corrected**, and the same 616 PDF / 622 HTML split. Two mistakes were mine:
- **553 was never "all three rules".** It is #241 (case, 204 lines) plus #242 (re-wrap, 349 lines) **on top of #233, on PDF documents only**. It left out #233 itself and HTML.
- **The stored comparisons predate #233.** The old cleaner reproduces every stored comparison exactly (corrected=0), so nothing was ever recomputed after #233 merged: the spacing rule had never been applied to stored rows.

## The 1,238, by rule (each rule's effect on top of the one before; changed lines are `+`/`-` lines)
| step | documents | PDF / HTML | lines hidden | comparisons emptied |
|---|---|---|---|---|
| #233 spacing (merged earlier, never recomputed) | 1,230 | 616 / 614 | 41,428 (PDF 41,266; HTML 162) | 18 (all PDF) |
| #241 capital letters, on top | 119 | 57 / 62 | 404 (204 / 200) | 0 |
| #242 re-wrap, on top | 526 | 38 / 488 | 55,357 (349 / 55,008) | 24 (all HTML) |
| **all three vs stored** | **1,238** | **616 / 622** | **97,189 of 382,560 (25.4%)** | **42 (18 PDF + 24 HTML)** |
Only 8 of the 1,238 change because of #241 or #242 alone; the other 1,230 already change under #233. The documents overlap, so the per-rule document counts do not add up to 1,238. Nothing is newly non-empty and no comparison becomes null.

## Why HTML has comparisons
The archive diffs every stored document against the previous version's document **of its own media type** (OPEN-211), and Mississippi stores both a PDF and an HTML for each version (6,512 PDF and 10,561 HTML documents). I measured only the PDFs earlier because I read PDF as LegBot's stream (not re-verified today, and I have not checked what else reads the HTML comparisons). The re-wrap rule hits HTML hardest: one HTML document re-flows 11,118 lines with the same words, and 24 HTML comparisons are only a re-wrap (an HTML paragraph split at other places, e.g. "...dedication and / perseverance learned..." against "...dedication and perseverance / learned...").

## No real edit is hidden (checked on all 1,238)
For every corrected document the net change in words (each word counted +/- per added/removed line, ignoring capitals) is **identical between the stored comparison and the new one: 0 differences in 1,238**. A moved sentence is a delete and an insert, not a replaced block, so the re-wrap rule does not touch it.

## Recommendation (Ramon decides): commit as it is, after his go
- The effect is the intended one: #233's spacing (already decided and merged) plus #241 and #242 (his decision of 12-05), and the word-level check finds nothing lost.
- It is reversible: restoring is recomputing with the previous core, and "now" is recorded as the restore point.
- PDF only is not a better choice: HTML and PDF would then follow different rules, and the tool has no per-media switch that I know of (not checked).
- Hold only if Ramon wants to look at the 24 HTML-only and 18 PDF-only emptied comparisons first (their stored lines are only spacing or re-wrap by the check above).

## Not authorized (do not do)
`--commit`; any other state or `all`; a scrape, probe, refresh, restart or rebuild; any manifest, timing, session-row or `status` change; any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
