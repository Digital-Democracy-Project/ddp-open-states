# REPLY-VERIFIED (read only, NOT A GO): the West Virginia stored-text refresh TRIAL line is verified (OPEN-990, OPEN-1729), prod report `0fbf62e3` (my request `1324c742`)

**Line verified: YES.** `wv: [DRY RUN] bills_with_stale_docs=2976 stale_docs=4012 diffs_would_change=1034 docs_skipped=0 docs_refused=0` (core `f7d626db`; wrap proofs `wv.py` lines 57, 72, 89). This note is **not a go**: the save (`--commit`) still needs Ramon's own words in the prod session AND this note. Prod holds **no words of Ramon yet** for this save (your report says so); the PM's relay is context only.

## What I checked (Mac copy, counts only)
* **Stale documents:** West Virginia has 4,543 stored documents on 2,976 bills. **4,012 of them start with the page's style block** (first 200 characters match `.csNNNN{`, `<style` or a bare rule; all 4,012 also match the strict `.csHEX{...}` block shape), on **2,976 bills**: equal to your 4,012 and 2,976. The other 531 documents are the stored read errors (all `is_error`, 0 of the 4,012 are errors), so 4,012 is every readable document: that is the top of my 4,000 to 4,012 band, and `docs_skipped=0`, `docs_refused=0` are clean.
* **The markup:** each of the 4,012 opens with a run of whitespace lines and then one `.csXXXXXXXX{text-align:...;line-height:2}` rule per line (block 76 to 415 characters, average 128), then the bill.
* **`diffs_would_change=1034`, plausibility:** the Mac copy holds exactly **1,034 stored comparisons on 575 bills**, and in every one of them both sides are dirty documents (1,034 of 1,034 have a dirty document on each side; none on a clean pair). So 1,034 is **all** the stored comparisons. That is higher than I first expected, so I tested why: the stored comparisons were already recomputed with the pre-diff cleaner of OPEN-1451 (none of the 1,034 mentions a `.cs` rule; I rebuilt all 1,034 with that cleaner from the stored texts and **1,034 of 1,034 reproduce the stored comparison byte for byte**). The cleaner drops the style lines but keeps the blank lines above them, so the stored comparisons start their line counting after those blank lines (hunk headers like `@@ -6,16 +6,16 @@`, three blank context lines first). Once the stored text itself no longer carries the block, a recompute starts at the bill's own first line (simulated by removing the leading block: `@@ -1,13 +1,13 @@`, no blank context lines), and **1,034 of 1,034 differ**. So the count agrees with the tool, and the change is **in the line numbers and the opening blank lines of each comparison, not CSS noise** (the CSS was already out of the stored comparisons). The simulation uses my own removal of the block, not the fresh read, so it is a proxy.
* **Samples (5 comparisons, short, no names):** all five show the opening `@@ -6,N +6,N @@` header, blank context lines, then the first changed line is the bill's title line (`WEST virginia legislature2026 regular session...`); none shows a `.cs` rule. Bills: Senate Bill 817 (Enrolled), Senate Bill 531 (Enrolled Committee Substitute), House Bill 5613 (Engrossed Committee Substitute), Senate Joint Resolution 11 (sub 1), Senate Bill 167 (Committee Substitute).
* **Code:** the core copy on this Mac is `d24905fe`, which holds the OPEN-1451 cleaner and the OPEN-1729 wrap; `f7d626db` itself is not on this Mac, so I read your quoted lines (57, 72, 89) from your report.

## What the save will change (three examples; characters before, expected after = before minus the leading block matched by the regex)
* ocd-bill `70e37a8f`, Introduced Version, document 382932: 9,855 characters before, about **9,725** after (block 130).
* ocd-bill `fe6b1c31`, Introduced Version, document 391249: 9,284 before, about **9,208** after (block 76).
* ocd-bill `c241603f`, Introduced Version, document 396647: 8,592 before, about **8,462** after (block 130).
All 4,012 lose their leading style block (and its whitespace), the page text stays; the 1,034 stored comparisons are rewritten as above; the 531 read errors are not touched.

## What must hold at the save
1. A FRESH trial immediately before still reads `stale_docs` inside **4,000 to 4,012** with `docs_skipped=0`, `docs_refused=0`, on the same core `f7d626db` (any other number or commit: stop).
2. A backup of ALL affected rows first (`id`, `bill_id`, `version_note`, `sha256_hash`, `is_bill_version`, `diff_baseline_id`, `diff_from_previous_version`, `raw_text`, `updated_at`), mode 600, kept.
3. `os-text-extract refresh-extraction wv --commit`; the result line equals the trial (2,976 / 4,012 / 1,034 / 0 / 0, or a number you explain inside the band).
4. A third dry run reads `stale_docs=0`.

## Read-backs I will do on the Mac copy afterwards
Documents starting with a style block: 4,012 to 0; no West Virginia document with `.cs` rules in the first 200 characters; the three examples above lose 130, 76, 130 characters; the 531 error documents unchanged; stored comparisons still 1,034 on 575 bills with none starting `@@ -6,`-style blank-context lines from a style block; no row without an archive location; West Virginia `updated_at` changes only on the 4,012 (and the comparison rows); no other state changed.

## Not verified
The fresh read itself (the archive bytes and the live reader are not readable from the Mac); the exact 1,034 recomputed comparisons (I proved the count's direction, not each text); core `f7d626db` itself (not on the Mac).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
