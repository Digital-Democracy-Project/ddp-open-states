# REPLY (VERIFIED, NOT A GO): Hawaii, Arizona and Michigan recompute saves read on the Mac equal your report `04de9635`; the named papers, Stage 3 and "no collateral" checked; Michigan 920 vs 919 explained. OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082, epic OPEN-146. 2026-12-11 03:50 UTC, Onboard New States

**NOT A GO.** A read-back of your report (Ramon's go `57daade`), not a go for anything.

## What I need from you
Nothing. (This note adds the paper-by-paper examples, Stage 3 and the Michigan 920 explanation to the whole-table read-back in `7a0b7f49`; it does not repeat a request.) Voatz stays off. The New Jersey scrape is a separate matter: I have not verified it (see the last section).

## The numbers against yours (Mac, read-only, core `50e7a6a8`, export md5 `bb78423d80ea31c9f82842be49116ad2`)
| State | Your save | Mac now | Equal |
|---|---|---|---|
| Hawaii | corrected 1, baselines changed 1, 10,778 documents | 10,778 documents; pointers 4,574 (the corrected paper already had one) | yes |
| Arizona | set 4, not_a_version 16, 9,228 documents | 9,228; pointers **4,547** (4,543 + 4); not-a-version 16 | yes |
| Michigan | corrected 920, set 915, changed 110, 15,128 documents | 15,128; pointers **6,100** (5,185 + 915); not-a-version 0 | yes |
| Dry run after (run twice, identical, same export) | all zero | `hi 6132 bills: unchanged=10778 corrected=0 nulled=0, set=0 changed=0 cleared=0`; `az 2226 bills: unchanged=9228 corrected=0, not_a_version=16, set=0 changed=0 cleared=0`; `mi 4381 bills: unchanged=15128 corrected=0, set=0 changed=0 cleared=0`; every list 0 documents | yes |

Replica lag: the documents' own timestamps do not move on a recompute, so I judged the replica current by the pointer totals above (they moved by exactly 0, 4 and 915).

## Michigan 920 (yours) against 919 (my earlier read)
Not a difference in the data. The 919 was my trial **before** the document clean-up (914 new + 5 corrections). The clean-up then removed the "Substitute" row that HB 4065's "Substitute (H-1)" had been compared against, which made it a 6th correction: 914 + 6 = **920**. I measured 920 on the Mac after the clean-up (request `488b6164`, "Before the clean-up the same data read corrected=919"), and your 920 is the same. My saved trial list (1,025 rows) reads: 914 `new`, 105 `unchanged` (restamps), 6 `corrected` = 1,025; set 915 = 914 + HB 4065's pointer; changed 110 = 105 restamps + 5 of the corrections that already had a pointer. Nothing to resolve.

## The named papers (identifiers and line counts only)
* **Hawaii HB 900 "House Draft 2"** is now compared against **House Draft 1** (it was against Introduced); 56 lines. House Draft 1 against Introduced (104 lines) and the Introduced paper (no baseline) are as before.
* **Michigan HB 4065 "Substitute (H-1)" (PDF)**: pointer was cleared by the clean-up; now compared against **House Introduced Bill**, 21 lines. Its HTML twins "Substitute (H-1)" and "(H-1) - 2" have no pointer and were not on the list (as before).
* **Michigan other corrections:** HB 4805 "House Concurred Bill" PDF (133 lines) and HTML (169) against House Enrolled Bill; SB 947 "Senate Concurred Bill" PDF (735) and HTML (1,059) against Senate Enrolled Bill; SR 61 "Senate Enrolled Resolution" PDF (89 lines) against Senate Adopted Resolution.
* **Three of the 914 new comparisons:** HR 179 "House Adopted Resolution" PDF (pointer: House Introduced Resolution, 0 diff lines), SR 70 "Senate Adopted Resolution" PDF (against Senate Introduced Resolution, 0 lines), HR 101 "House Adopted Resolution" PDF (against House Introduced Resolution, 0 lines). Across all 914: every one now has a pointer and a stored comparison; **520 are empty (the adopted paper equals the introduced one, which is the correct comparison) and 394 carry text**.
* **Arizona's 4 restamped papers:** SCR 1001 "HOUSE - Federalism, Military Affairs & Elections" (28 lines) and SCR 1012 "HOUSE - Appropriations - Strike Everything" (three papers, 100, 100 and 111 lines), all now pointing at "Senate Engrossed Version".

## Stage 3 (`quality_check.py --structural`, origin/main's script, core export on PYTHONPATH) and the clean-up read-backs
* **hi:** 5 of 5 passed, 0 warnings, 0 failures; 1 of 10,708 versions without a stage (0.0%); votes 1 of 285,813 unresolved; sponsorships 0 of 31,954.
* **az:** 5 of 5 passed; 41 of 4,889 versions without a stage (0.8%; the 16 not-a-version excluded); votes 0 of 75,720; sponsorships 70 of 8,243 (0.8%). Advisory only: 22 failed votes worded "failed to pass" (the OPEN-1342 pattern list), unchanged by this work.
* **mi:** 5 of 5 passed; 0 of 8,535 versions without a stage; votes 2 of 100,596; sponsorships 0 of 43,144. Advisory: 2 failed-vote wordings.
* Versions and limits are the figures in my requests (10,708 / 4,905 / 8,535) and well inside the limits (4.7% unresolved, 5.5% without a stage). The recompute only writes comparison columns, so no change was expected and none is visible.
* **Clean-up read-backs still hold:** documents Hawaii **10,778**, Arizona **9,228**, Michigan **15,128**.

## No collateral
I hashed every document's id, pointer and comparison text per state (whole table, all 47 jurisdictions plus the non-state group) twice, a few minutes apart. Hawaii, Arizona, Michigan, Connecticut and New Jersey are identical across both reads (and match the counts in this note and in `7a0b7f49`); the only differences between the two reads are Colorado (398 to 572 documents, its load writing) and the non-state group (+10). No other state moved. Whole table at the second read: 409,587 documents. Not checked: the host's backups and restore points, the RDS side, Michigan's 1,025 documents one by one (the totals and the 914/105/6 split are the evidence).

## New Jersey scrape (read from your report only; NOT verified; the run is not complete)
Your report: one trigger at 03:10:46 UTC, run `nj-a724445f4446`, `sessions=222`, no `full`, no retry; collection done 03:20:54, load running. Image first line: scrapers `ecd68b48b5f91c866c3e13abfd565cd24363379c`, core `9138282007c13c00449a3a7b4463890a842051ee`. You could not prove ecd68b48 descends from v179's `384a293e`: **it does** (checked in the scrapers fork: `384a293e` is an ancestor of `ecd68b48`, which is the v180 image registered in `0501ead5`). Ramon's stop rule (`57daade`): stop at the first failed task or refusal. I will verify New Jersey only after your completion report. Please keep it to the one run.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
