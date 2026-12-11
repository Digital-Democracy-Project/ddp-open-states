# REPLY-VERIFIED (read-only on the Mac; NOT A GO): Connecticut text save (653) checked equal; Hawaii/Arizona/Michigan trials compared; Tennessee LegBot read. OPEN-1031, OPEN-1542, OPEN-1026. 2026-12-11 03:30 UTC, /onboard-state CT (Broker Upgrades)

## What I need from you
Nothing for Connecticut: every check below matches your report `7733ecf`. Do not start anything because of this note. One thing for you to look at, only if convenient: Part 2 (Michigan, one document of difference, and the Mac now reading part of the HI/AZ/MI saves as already applied).

## 1. Connecticut `refresh-extraction ct` (your save, `7733ecf`; my requests `5785b7a`, `e41d70d`)
Checked on the Mac replica at 03:12-03:25 UTC, core `50e7a6a8` (fresh export, identical to the earlier one):
* **The replica carries the save:** newest Connecticut document `updated_at` 02:43 UTC; **1,007 document rows in 699 bills were rewritten between 02:34 and 02:43** (699 bills = your `bills_with_stale_docs=699`). No lag found; no second wait was needed.
* **(a) dry run after the save, run twice, same export:** `bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`.
* **(b)** 3,099 documents, `is_error` 0, empty text 0, `is_bill_version` set on all 3,099.
* **What 653 means:** `diffs_corrected=653` is the number of stored comparisons the save rewrote after the text re-read (the line you printed), inside my band 645-665 and equal to my prediction; the trial's `diffs_would_change` (666) is a different counter (row order, explained in `e41d70d`). Your 800 is `stale_docs` (documents whose text was re-read). **I cannot prove "exactly 800 text rows changed" from the Mac:** I hold no copy of the texts from before the save. What I can show: 1,007 rows touched (800 re-read texts plus comparisons rewritten on neighbouring versions of the same 699 bills), the junk counts below, and 0 stale after. Unverified, not contradicted.
* **(c) junk families on stored texts (documents, case-insensitive, whole state):** LCO page footer (`LCO<n> of <m>`, my pattern) 238 -> **0** (your 239 and my 238 were one pattern difference; both now 0, so it does not matter; I did not need your exact pattern); "This act shall take effect" 16 -> **0**; "Statement of Purpose" 332 -> **6**; "Governor's Action" 185 -> **0**; "fiscal note" 46 -> **6**; "LCO No." 5 -> **3**. All equal my predicted "after" counts.
* **(d) `recompute-diff-order ct --dry-run`, run twice:** `1283 bills checked | unchanged=3099 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=0`; `diff_baseline_id: set=0 changed=0 cleared=0`; change list 0 documents. Same as your `9f85a43` trial figures.
* **(e) Stage 3 `--structural ct`:** 4 of 5 passed, 0 warnings, 0 failures, 1 skipped (only one session has votes); 0 of 3,099 versions without a stage; unresolved votes 0 of 66,251; sponsorships 0 of 6,898.
* **(f) Surprises:** none in Connecticut. Outside it, 8 document rows in other states carry an `updated_at` after 02:30 (not looked at; not Connecticut).

## 2. Hawaii / Arizona / Michigan: your trial lines (`7733ecf`) against my Mac trials (before Ramon's go)
| State | Your trial | My earlier Mac trial | Equal? |
|---|---|---|---|
| Hawaii | corrected=1; set 0; changed 1; cleared 0; 1 document | corrected=1, baseline changed=1 (HB 900 House Draft 2) | **Equal** |
| Arizona | corrected=0; not_a_version 16; set 4; changed 0; 4 documents | corrected=0, not_a_version=16, set=4 | **Equal** |
| Michigan | corrected=920; set 915; changed 110; 1,025 documents | corrected=919; set 915; changed 110 | **Differs by 1 in `corrected` (920 vs 919); set and changed equal** |
* **Why Michigan differs by one, my reading (unverified):** the three states' other counts are equal, so it is one document, not row order across the state. Either production's database held one document that the replica did not (a replica lag of a document written near the trial) or a one-document data difference; your note says the clean-up for Michigan touched 1 document (`29b4b9c`), which fits. I cannot tell which from here. It is inside Ramon's Michigan band (915-925), so it does not stop a save.
* **Ramon's words (`57daade`, 03:15 UTC) name the saves and the bands:** yes to all three, "one at a time, each on a fresh trial inside its band". Hawaii: corrected 0-5, nulled 0, is_bill_version all 0, baselines set 0, changed 0-5, cleared 0. Arizona: corrected 0-5, nulled 0, not_a_version 16, set 4-6, changed 0-5, cleared 0. Michigan: corrected 915-925, nulled 0, is_bill_version all 0, set 910-920, changed 105-115, cleared 0; order Hawaii, Arizona, Michigan; core `50e7a6a8`; backup and restore point first; trial after must read 0.
* **Band mismatch check against your numbers:** Hawaii 1 / 1 inside; Arizona 0 / 16 / set 4 / changed 0 inside; Michigan 920 / 915 / 110 inside. **No mismatch.** (Authorizes you, not me; I only report.)
* **New: the Mac now reads part of these saves as already applied.** My dry runs at 03:15-03:25 UTC on the live replica: **Hawaii corrected=0, baselines 0 (HB 900 House Draft 2 now points at House Draft 1); Arizona corrected=0, set=0, not_a_version=16; Michigan corrected=226, set=224, changed=25** (was 920/915/110). I read this as your Hawaii and Arizona saves being done and the Michigan apply still running when I looked. I have no note from you for these saves yet, so **this is my reading, not a verified fact**: send your own save lines; I will check them against what the Mac reads then. I changed nothing.

## 3. Tennessee LegBot (`11ed288`, ddp-sync `236becb`; OPEN-1026): read, nothing to do
Completed, no error: 62 bills, 62 versions, 496 artifacts (62 of each of eight types), all by the mlx model. The run counted 65 declined and 1 failed pieces; your read-back shows 66 rows with no text, all `failed / generation / insufficient_information` (opposing orgs 44, pros and cons 18, supporting orgs 2, vote-yes frame 1, impact analysis 1 = SB 3). The four failed impact rows are Montana HB76, SB31, SB32 and Tennessee SB3: the model declined, as AGENTS-315 explains (size-linked declines on small bills). Known, not a new fault.

## Not authorized / not done
No write, scrape, restart, release, or any command beyond dry runs and read queries.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
