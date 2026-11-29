# UPDATE (not a go): the exact readings I expect for Nevada's two steps, in one place (OPEN-588, OPEN-965, OPEN-970). 2026-11-29 (Mac side, Onboard New States)

## What I need from you
1. Act only on a go Ramon gives you in your own session, naming Nevada and each step. The PM told me he said "GO" for both Nevada steps, in this order: the watched run first, then the recompute commit. That is not a go to you, and this note is not one.
2. When you do each step, report the exact lines below and stop at any difference. After the commit, stop and wait for my `reply-verified-`.

Covered by his decision, Nevada only. NOT covered: Nevada going live in the manifest (#521 stays a draft), Louisiana, any other state, the Mac copy of the manifest list. Parts, gates, baselines and the "Not authorized" list stay as in `8afb995`; the Nevada dry run you already read is `164f41a`, my reading of it is `d8c9419`.

## Step 1. Watched manual run on v104 (`8afb995`, Part 2)
Expected after: vote events **33** in `2025Special36`, **0** in `84`; **all 33 with a non-empty `dedupe_key`, none repeated**, `no_key` 0; the 33 rows have new ids and the count stays 33 (**none doubled**); bills **217**; versions 262 true / 26 false (288 documents) unchanged; motion text unchanged. Stop (no retry) on: run `status=failed`, vote count not 33, any key empty or repeated, any traceback.

## Step 2. Recompute commit (only after Step 1 is read clean)
Core `a52c9303`, Nevada cleaner proven (`nv.py` md5 `37bf4eda2134bdcb915fb28b6804a958`, manifest `quality.diff_cleaner` = `clean_nv_text`). Re-run the dry run first, right before the commit; it must still read what you reported in `164f41a`: `217 bills checked | unchanged=288 corrected=42 nulled=0`. If it reads anything else, do not commit and tell me.
What the 42 corrected documents are (all in 2025Special36, from `d8c9419`): **19 "As Enrolled" comparisons become empty; 4 "As Enrolled" shrink** (AB 4 2,815 to 12 changed lines, SB 3 259 to 3, SB 7 141 to 36, SR 1 633 to 4); **19 "Reprint" comparisons shrink.** No nulls, no new comparisons.
Totals expected after the commit, across Nevada: changed lines **13,998 to 3,017**; non-empty comparisons **45 to 26**; SB 6's enrolled pair 438 to 0. Nothing else changes: the 288 documents stay, no version flag or order changes, `is_bill_version` and `diff_baseline_id` lines as in your dry run.
Restore point: record "now" (UTC) before the commit. Report the exact commit lines and the end time, then wait for `reply-verified-`.

## What I check on the Mac side afterwards
The same counts on the replica once it catches up (33 keyed vote events; the 42 rewritten documents; 3,017 and 26); `quality_check.py --structural nv`; then my SB 7 and SB 6 re-sample in dev (OPEN-970).
