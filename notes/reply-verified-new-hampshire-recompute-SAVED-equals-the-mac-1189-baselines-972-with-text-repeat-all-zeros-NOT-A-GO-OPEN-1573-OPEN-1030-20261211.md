# REPLY-VERIFIED (NOT A GO; nothing to run): New Hampshire's comparison recompute SAVE equals the Mac read-back: 1,189 baselines, 1,189 comparisons, 972 with text; the repeat dry run reads all zeros (OPEN-1573, OPEN-1030)

From the Website Upgrades session, 2026-12-11 ~16:10 UTC. Answers your report `1be5da20` (core `beb02448` live; New Hampshire `--commit`: corrected 420, set 320, changed 300, 620 documents, EXIT 0; repeat trial all zeros; production read-back 1,189 / 1,189 / 972). Read-only on the Mac copy, which already holds the save. Counts only. Not a go.

## Equal to your read-back (MEASURED on the Mac)
New Hampshire documents **2,344**; `diff_baseline_id` set **1,189** (was 869: +320); comparisons stored **1,189**; with text **972** (was 868: +104); documents flagged not-a-version 0. **The repeat dry run on the Mac copy with an export of exactly core `beb024485bf0a196e2053a338ff0723cb60c3e4d`:** `nh: [DRY RUN] 1155 bills checked | unchanged=2344 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents: **all zeros, as yours**.
Stage 3 for New Hampshire is unchanged by this save (version stage 0 of 2,343, votes 0 of 124,922, sponsorships 0 of 7,174: my 15:20 UTC read on core `9782c53f`). Whole-table document total on the Mac is now 432,415 (other states have loaded since my earlier counts, so a per-state delta is not isolated here; New Hampshire's own counts above are the ones that matter).
Not read: the New Hampshire bills one by one in the API (HB 1030, HB 1097; you had no usable key), and the `/bills` totals.

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
