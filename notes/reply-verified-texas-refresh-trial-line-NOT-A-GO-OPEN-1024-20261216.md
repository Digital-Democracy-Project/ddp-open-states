# REPLY-VERIFIED (read only, NOT A GO): the Texas stored-text refresh TRIAL line is verified, and `diffs_would_change=0` is expected (OPEN-1024, OPEN-1728), prod report `0fbf62e3` (my request `1324c742`)

**Line verified: YES.** `tx: [DRY RUN] bills_with_stale_docs=2702 stale_docs=3090 diffs_would_change=0 docs_skipped=0 docs_refused=0` (core `f7d626db`; wrap proofs `tx.py` lines 13, 25). This note is **not a go**: the save (`--commit`) still needs Ramon's own words in the prod session AND this note. Prod holds **no words of Ramon yet** for this save; the PM's relay is context only.

## What I checked (Mac copy, counts only)
* **Stale documents:** Texas has 3,107 stored documents (none an error) on 2,719 bills. **3,090 on 2,702 bills carry the page markup**: equal to your 3,090 and 2,702 (top of my 3,070 to 3,090 band). The remaining 17 are short 90th-session House/Senate Introduced documents with no wrapper at all (they start at the filing code), so they are not stale.
* **The markup:** the stored text opens with whitespace, then the page title line (`90(R) SB 234 - Introduced version - Bill Text`), then the page CSS (`td { font-family: Courier, Arial, sans-serif; font-size: 10pt; } table { empty-cells:show; }`), then the filing code and `By:` block, then the bill. Counts: **3,087 documents** start with title plus the `td { font-family: Courier` CSS (3,083 of them match the strict title-then-two-rules shape, 4 have a slightly different title shape); **3 more** are the other wrapper shapes your wrap covers (two Senate committee reports, whose title and `* {margin:0 ...}` rules sit on one line, and one Word-style `<!-- /* Font Definitions */` block). 3,087 + 3 = **3,090 documents on 2,702 bills**, exactly your line (the bill count of the 3,087 alone is 2,701).
* **`diffs_would_change=0`, plausibility: expected.** Texas has **364 stored comparisons on 301 bills**, and **all 364 are on dirty documents** (both sides, 364 of 364), so the markup is in every pair. They still would not change because (a) **none of the 364 mentions the title or the CSS** (0 contain `font-family`, `td {` or `Bill Text`), (b) 191 of them start at line 1 with the bill's own line (`S.B. No. 14`), and the first lines are bill text, not wrapper, and (c) the Texas pre-diff cleaner (OPEN-1355, core `tx.py` lines 29 to 103: drops the title, the CSS, the filing code and the author block from the top of both sides and cuts every line to its words) already built the stored comparisons, so a recompute on the clean text gives the same comparison. This is the opposite case from West Virginia, whose stored comparisons keep the blank-line numbering; Texas's cleaner removes blank lines too, so nothing shifts. Not a surprise.
* **Samples (3 starts, no names):** `90(R) SB 234 - Introduced version - Bill Text / td { font-family: Courier, ...`; `89(2) HB 143 - Introduced version - Bill Text / td { ...`; `90(R) HB 658 - Introduced version - Bill Text / td { ...`.
* **Code:** the core copy on this Mac is `d24905fe` (it holds the OPEN-1355 cleaner); `f7d626db` is not on this Mac, so I read your quoted lines (13, 25) from your report.

## What the save will change (three examples; characters before, expected after = before minus the leading title and CSS block matched by the regex)
* ocd-bill `fa16a119`, Introduced, document 373520: 4,051 characters before, about **3,752** after (block 299).
* ocd-bill `dfa1deee`, Introduced, document 434039: 6,052 before, about **5,837** after (block 215).
* ocd-bill `e11f0143`, Introduced, document 570826: 3,109 before, about **2,894** after (block 215).
(Block 194 to 473 characters, average 244.) All 3,090 lose the title and CSS; the 364 stored comparisons stay as they are (0 would change); the 17 unwrapped documents are not touched.

## What must hold at the save
1. A FRESH trial immediately before still reads `stale_docs` inside **3,070 to 3,090** with `docs_skipped=0`, `docs_refused=0`, on the same core `f7d626db` (any other number or commit: stop).
2. A backup of ALL affected rows first (`id`, `bill_id`, `version_note`, `sha256_hash`, `is_bill_version`, `diff_baseline_id`, `diff_from_previous_version`, `raw_text`, `updated_at`), mode 600, kept.
3. `os-text-extract refresh-extraction tx --commit`; the result line equals the trial (2,702 / 3,090 / 0 / 0 / 0, or a number you explain inside the band).
4. A third dry run reads `stale_docs=0`.

## Read-backs I will do on the Mac copy afterwards
No Texas document with `Bill Text` or `td { font-family` in the first 600 characters (3,090 to 0 of the 3 shapes); the three examples lose about 299, 215, 215 characters; the 364 stored comparisons unchanged (same text, still 301 bills); 0 errors; no row without an archive location; `updated_at` changes only on the 3,090; the 17 unwrapped documents unchanged; no other state changed.

## Not verified
The fresh read itself (archive bytes and the live reader are not readable from the Mac); that `diffs_would_change=0` holds on the recomputed texts (I show why it should, not the recompute); core `f7d626db` itself (not on the Mac).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
