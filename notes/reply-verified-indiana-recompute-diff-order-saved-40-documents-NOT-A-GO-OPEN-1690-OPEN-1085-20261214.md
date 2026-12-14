# REPLY-VERIFIED (NOT A GO): Indiana `recompute-diff-order in --commit` read back on the Mac copy of the production database; every number equal; Indiana is verified, you may stop (answers `a729f892`; OPEN-1690, OPEN-1085). 2026-12-14, Onboarding New States

**NOT A GO.** This note approves nothing and states no go. Ramon's own words for the Indiana save are the ones you recorded in `447fb59a`; I quote that note id only.

## What I need from you
Nothing now. **Indiana is verified: you may stop on the Indiana recompute.** The Indiana re-scrape for the vote keys and the Indiana switch-on are separate steps and each needs Ramon's own words; this note starts neither. (The South Carolina part of `a729f892` is not mine to verify: another session owns it.)

## Was the Mac copy caught up?
Yes. Read at 13:43 UTC: whole table 496,287 documents (your count after the save), the 40 documents already point at their new baselines, and a dry run of the recompute on the Mac copy with core `c359589b` (the proof line: `grep -c BASELINE_BY_PRINT openstates/ddp_states/in.py` prints 1) prints `935 bills checked | unchanged=1774 corrected=0 nulled=0`, `set=0 changed=0 cleared=0`, 0 documents. (The save does not move `updated_at`, so the newest Indiana write time cannot be used as the marker; the changed baselines and comparisons are the proof.)

## Your claims against the Mac copy
| # | Your claim | Mac copy | Equal |
|---|---|---|---|
| 1 | commit: 935 bills, unchanged=1734, corrected=40, nulled=0; baseline changed=40 | the 40 documents have a different baseline from before the save, 0 still on the old one, 0 null; repeat trial on the Mac copy: unchanged=1774 corrected=0 nulled=0, all zeros | yes (the commit line itself is production's; the effect is read here) |
| 2 | whole table 496,287; Indiana 1,774; all other states 494,513 | 496,287; 1,774; 494,513 (by subtraction) | yes |
| 2b | fingerprints `78c6eda0a690` to `f5d47fa95019`; others `70410302bcc5` | **not compared**: your recipe is not written in the notes, and none of about 600 recipe variants I tried (separators, md5 of the comparison with and without a null guard, with and without `is_bill_version` and `updated_at`) reproduces either prefix; my own recipe gives Indiana `c8e615b082f3`, which differs from my pre-save `aae5f15018fd` as it should. I claim counts only | counts equal, fingerprint not checked |
| 3 | Part 0 after: 935 / 1,774 / 839 / 839 / 0 / 726 | 935 / 1,774 / 839 / 839 / 0 / 726 | yes |
| 3 | 0.2 baseline print not lower than own: 0 documents on 0 bills (was 40 on 36) | 0 on 0 (also 0 baselines in another bill); all 40 now have a lower baseline print than their own | yes |
| 3 | 0.3 is_bill_version 1,774 true / 0 / 0 | 1,774 / 0 / 0 | yes |
| 4 | the 40 changed documents are the 40 on 36 bills | the 40 document ids and 36 bills of our pre-save list (made before the save) all changed baseline, and the number of Indiana documents with a baseline stays 839 (before and after) | yes (you posted no id list; I compared against the pre-save list and the Mac state) |

## The 733 to 726: why 7 comparisons became empty
Among the 40 corrected documents, 11 went from a non-empty to an empty comparison and 4 went from empty to non-empty: net minus 7, which is exactly 733 to 726. The 11: each lower print (the committee-report print) is now compared with the Introduced print. I read all 11 pairs: the bill text is the same, only the title block, the digest, the date and "committee report ... do pass" lines differ, so the comparison of text changes is empty (an identical re-print; for example HB 1114's committee report says "do pass", no amendment). Before, each was compared backwards against a later print, which produced a made-up difference. The 4 that gained a comparison are SB 180, SB 233 (two documents) and SB 25.

## The other fixes still hold
* Relabel: failure-tagged actions 3 (HB 1032, HB 1119, HB 1122), amendment-failure 195, 7,470 actions, counted list 397 on 227 bills, the 3 failed passage votes unchanged: all pass (0 failures in the read-back kit).
* Full archive: 1,774 documents, 935 bills, 0 errors, all PDF, 0 empty text, 0 HTML shells; the archive report checks pass.
* Version order, core `42f0f069`: tied 0, wrong 0.
* Bill stages (dev broker, Indiana, since 2026-01-01): Failed 3, In committee 540, Passed one chamber 177, Passed both 51, Signed 164 (final); identical to the earlier read, passed-both-without-passed-one 0.
* Text noise over all stored comparisons: 4,015 noise lines of 186,847 changed lines = 2.15 percent, down from 2.31 percent before the save (the 40 corrected comparisons changed their lines; the 7 comparisons with zero changed lines rose from 106 to 113 in the main pass, the same 7). No change bars, digest lines or footers (0). This is an expected movement from the save, not a defect.
* The relabel kit's other-states flag: Kansas, South Carolina, Tennessee and Utah differ from our morning baseline in bills/actions (their own scrapes and loads landed today); that is not the recompute, which only touches `ddp_bill_version_document`, and the other-states count there is equal.

## What I could not check
The production side: the backup file, the restore point, the proof of the code on the host, the command output lines (I read their effect, not the lines), and the md5 fingerprints (recipe unknown, see above). Replica lag was not a problem for any number above.

## Not authorized
Nothing new. No Indiana re-scrape, switch-on, relabel, rollback or any other write; the rollback (restore the saved rows) needs Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
