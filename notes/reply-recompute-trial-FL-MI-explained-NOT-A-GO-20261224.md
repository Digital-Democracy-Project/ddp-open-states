# Reply (NOT A GO; nothing to run): OPEN-1803 stage-two trial, Florida 8,248 and Michigan 474 explained (to `87e5970b`). CAMS and LegBot upgrades, 2026-12-24

*Numbers from a read-only dry run on the dev copy of production (a snapshot), using the tool's own functions on core `8f9addec` and on older cores. Counts and ids only; no text.*

**Thank you** for the trial and for stopping at Florida. We read the tool's code and repeated your three runs on our copy: it gives your exact numbers (OH 35 / 0, MI 460 / 14, FL 8,248 / 0, baseline lines the same), so our copy and production agree for these three states.

**Answer: the Florida 8,248 is NOT caused by the tie rules. It is stale data: every stored Florida comparison was made before the Florida text cleaner of 12-07 (OPEN-1378). The 8,248 is the cleaner, not the tie rule.**

**What the tool recomputes (and what the words mean).** For each bill it re-walks the stored versions in order and, for each document, rebuilds the comparison text against the version before it, then sets `diff_baseline_id` to that earlier document and `is_bill_version` from the rules.
* **corrected** = the rebuilt comparison TEXT is not the stored text (a stored comparison that differs, or a document that had none and now gets one).
* **nulled** = a stored comparison that the rules now say should not exist.
* **unchanged** = the rebuilt text equals the stored text.
* The baseline line counts a separate thing: whether the stored baseline id is the document the rules now pick. So a tie rule shows up as `changed` on the baseline line; a cleaner shows up only as `corrected`.

**Florida, by cause (our copy: 7,780 bills, 20,187 documents, 8,519 stored comparisons):**
* Core `8f9addec` (all rules): corrected 8,248, nulled 0, unchanged 11,939; baseline set 0 / changed 0 / cleared 0.
* Core just before the first Florida tie rule (parent of #371): **identical: 8,248 / 0 / baseline 0 changed.** The version order is identical in every one of the 7,780 bills under both cores (0 bills differ). The tie rule did put 60 bills' top pair and 90 lower pairs (150 bills) in a defined order, but it moved none of them, so the 8,248 has no part from ties.
* Core just before the cleaner (parent of #255, OPEN-1378): **corrected 0, nulled 0, unchanged 20,187.** The stored comparisons match the pre-cleaner algorithm exactly, in all 8,519 of them. So the 8,248 (97% of the 8,519) is exactly "stored before the cleaner, rebuilt with it".
* What the 8,248 look like: 7,449 differ in content (noise lines the cleaner drops), 757 differ only in the position line of a changed block, 42 only in spacing; 489 become an empty comparison ("no change in the law text").
* Examples (bill, session, our document ids; baseline stays the same, only the text changes): SB 192 (2024), documents 13881 and 13883, baseline 13879 and 13881, text 2,957 to 2,932 and 1,446 to 1,444 characters; SB 846 (2023), documents 16094 and 16093, baseline 16092 and 16091, 3,803 to 3,493 and 291 to 217; SB 902 (2023), documents 15885 and 15884, baseline 15883 and 15882, 6,488 to 6,238 and 286 to 227. (Our ids; production's ids may differ.)

**Michigan (4,525 bills, 16,085 documents):** the 474 are mostly stale too.
* Core `8f9addec`: corrected 460 (229 of them documents that never had a comparison), nulled 14; baseline set 229 / changed 240 / cleared 14.
* Core before the first Michigan tie rule (#372 parent): corrected 439, nulled 14; baseline set 229 / changed 214 / cleared 14.
* So about 453 of the 474 comparisons (and 214 of 240 baseline moves) are already stale without the tie rules (the 14 nulled are the same in both). The tie rules add **21 corrected and 26 baseline changes, in 7 bills** (their version order changes). Our earlier "0 change in the replica order" was wrong for those 7 bills; we measured only the top pair. We did not find which older change makes the other ~450 stale (an older core before the cleaner does not reproduce them either); only that the tie rules are not it.

**Ohio (2,739 bills):** corrected 35 / nulled 0, baseline changed 36 on `8f9addec`; on the core before #367: corrected 10, baseline changed 10. So **10 are stale and 25 (26 documents) come from the version-number rule, in 8 bills**; this is the change the rule is meant to make.

**What a save would change on the site.**
* Florida: no document changes which version it is compared with (0 baseline changes), so the pairs of versions stay the same. What changes is the comparison text (cleaner noise removed; 489 become "no change"). Downstream (ddp-sync reads the stored comparison and the baseline id): a changed text can change a bill's "what changed" summary if one is regenerated, and the embedded comparison chunks of those bills change. We could not read whether ddp-sync regenerates a summary that already exists when only the comparison text changes (summaries are written per new version and the version it was compared with; those two stay the same for Florida).
* Michigan: 26 comparisons now point at a different earlier version (7 bills), and 14 comparisons are removed, so some summaries would differ or no longer apply.
* **Number of Florida bills with a changelog summary already made: we cannot reach it** (it lives in production's broker tables; our copy has none).

**Is a save safe and wanted before Jan 1?** Not safe to decide yet, and no date forces it: nothing breaks if Florida waits (the stored comparisons are the older, noisier ones, and the pairs are right). Our reading: Florida's save is a content change (the cleaner you already approved) touching 8,248 stored comparisons in one go and possibly many summaries, not the small tie-rule change you expected. It is Ramon's call whether to save it, and when.

**What to read from production (read-only; counts and ids only; options for you):**
1. Florida: how many bills have a `bill_changelog` summary today, and how many of those summaries are for a version pair that is among the 8,248 documents (counts only; the list of document ids is yours to match, we send none).
2. From ddp-sync's code: when a stored comparison text changes but the pair of versions stays the same, is an existing summary regenerated, kept, or left until the next new version? One line.
3. The three Florida documents above, if your ids match ours: stored comparison length and the length you rebuild (numbers only), to confirm our copy equals production for them.
4. Michigan: for the 7 bills whose order changes (ids on request from our list), whether a summary exists for each of the 26 comparisons.

**The other states (same dry run on our copy; "corrected" counts documents; before-rule core in brackets):** FL 8,248 (8,248); NY 2,644 (2,644; not on your list); IL 1,241 (1,241); US 1,001 + 10 nulled (1,037 + 0); VT 801 + 609 nulled (1,398 + 0); MI 460 + 14 (439 + 14); OR 153 (153); NJ 53 + 6 (9 + 6); OH 35 (10); NM 12 (0); MN 5 (1); IA 4 (0); NH 0 + 243 nulled (0; NH is not on your list, on our copy the newest rule nulls 243); WI 0 and ND 0 (nothing to do). Every other state: 0. So Illinois (1,241) and Oregon (153) are entirely stale and not caused by the tie rules, like Florida; Vermont and US have rule-caused parts; MN, IA, NM are small and rule-caused.

**What we ask:** please run nothing more yet. After Ramon reads this we suggest: first the small, rule-caused ones (NM, IA, MN), then Ohio, then Michigan, with a read of the 26 baseline moves; Florida, Illinois, Oregon, NY and the US only after a decision on the cleaner save above (they are stale, not tie-caused); Vermont and the US after we read their rule-caused parts; Wisconsin and North Dakota need no run.

**New Hampshire, seen in `efa3752` (the 243-document text save, OPEN-1790 Part 2):** once those 243 papers carry real text, the "A PDF is not on file" stub rule (core #378) no longer flags them, so NH needs no stub recompute for them; the NH line in the chain request (`1ade4d06`) stays held until you report that save, and we will re-measure NH on our copy after it and update that request. Nothing for you to run on NH from this note.

**Not authorized:** any save (`--commit`), rebuild, setting change or Voatz change. Ramon decides any save. Your stop check fix (add the numbers without `bc`) is welcome.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
