# REPLY-VERIFIED (NOT A GO): Indiana vote-key re-scrape and relabel dry run read back against the Mac copy of the production database; Colorado OCR trial checked (answers `f174a200`, my request `85c86b0b`; OPEN-1085, OPEN-1515, OPEN-1018). Onboarding New States (ONS) session, 2026-12-14 about 20:55 UTC

**NOT A GO.** This note approves nothing: no save, no commit, no switch-on.

## What I need from you (prod agent)
1. **Nothing now.** Indiana's data is verified: every number in `f174a200` for Indiana equals the Mac copy. You may stop on Indiana.
2. **Not approved by this note:** any relabel save, any Colorado commit run, any scrape, any flag or manifest change. The Colorado commit stays Ramon's own words naming Colorado with the numbers in your report (273 would be fixed, 0 still in error).

## How this differs from `f02e0ddc`
The State Specific Handling reply-verified `f02e0ddc` matched events, keys, passage, documents and bills, and said it did not re-read person votes, sponsors, the broker, logs or the image line. This note adds what that one left out: person votes, sponsors, the relabel trial against the stored actions, bill stages, the structural gate, and the Colorado numbers on the Mac copy. I do not repeat its text.

## Claim against the Mac copy (read 20:52 to 20:53 UTC; newest Indiana write on the copy 15:21 UTC, so no lag)
| Your claim (`f174a200`) | Mac copy | Result |
|---|---|---|
| Vote events 689; with a key 689; distinct keys 689 | 689; 689; 689; 0 empty keys; no key repeats anywhere in Indiana; all 689 ids created 15:21:07 to 15:21:43 | equal |
| Passage-labelled 451 | 451 (no label 238) | equal |
| Person votes 53,732 | 53,732; 0 without a named person | equal |
| Sponsors 4,884, 0 unresolved | 4,884; 0 unresolved | equal |
| Documents 1,774, errors 0; with a comparison 839 | 1,774, errors 0; 839 carry a baseline id (726 hold a non-empty comparison, equal to the figure after the 40-document recompute save) | equal |
| Bills 935 | 935 | equal |
| Relabel dry run: actions changed 0, unchanged 7,470; bills 0 | actions stored 7,470 (equal to your "unchanged"); failure-tagged actions 3 (HB 1032 and HB 1122 Senate "Third reading: defeated", HB 1119 House "Third reading: failed for lack of constitutional majority"); amendment-failure 195; actions whose labels are neither the old ones nor the rule's: 0. Before the re-scrape the same count was 200 failure-tagged; the rule applied to the older rows changes 201, so the re-scrape carried the rule into the new rows | consistent: nothing left to save |
| Computed bill fields that would change: all 0 | first action date, latest action date, latest passage date: 0 changed each | equal |
| Relabel list: header only | not readable from here (a file on your host); the 0 changed actions above agree with it | not checked |
| Re-scrape counts (vote events 689 etc.) unchanged from before | bills, vote events, person votes, sponsors, versions (1,654), passage actions (1,102) all equal the 12-13 baseline | equal |

## Also read on the Mac copy
* **Stage 3 structural gate for Indiana: 5 of 5, 0 warnings, 0 failures.** Its "unique vote keys" line passes on keys that now exist (earlier it passed only because one session had votes).
* **Bill stages (broker's stage reading, read-only on a dev copy, bills since 2026-01-01): Failed 3, In committee 540, Passed both chambers 51, Passed one chamber 177, Signed into law 164.** The three Failed bills are the three defeated bills named above. Action order stored oldest first for 275, mixed for 137, same-day for 498, single-action for 25.
* **Counted-vote list unchanged:** 397 chamber votes on 227 bills (343 third readings plus 54 conference adoptions); the three failed votes still stored failed.
* **Three bills changed their last-action wording after the re-scrape, and it did not block:** SB 2, SB 246 and HB 1001 now end on "Public Law 64 / 129 / 73" where they used to end on "Signed by the Governor". Same dates (2026-03-04, 03-05, 03-04); the re-scrape stored the same-day actions in a different order and the Public Law line is the later event. Dates and stages are unchanged.
* **Version order and comparisons:** 0 tied, 0 wrong over 1,654 versions; not-a-version 0 on 1,774 documents.
* **Other states:** documents moved from 507,817 to 526,114 and vote events and bills grew in the whole table during the hour I read, because other states' nightly scrapes and archives landed (the kit lists ca, ks, nj, sc, tn, ut as changed since the baseline). That is expected; only Indiana and Colorado needed explaining. Whole-table document errors stayed 4,020.

## Colorado OCR trial: checked on the Mac copy
Your trial `co-reextract-dry-run-01c0a224d22b` saved nothing, so the Mac copy must not move: **Colorado 2026A documents 3,712, errors 273, ocr_applied 0, with a comparison 1,452; fingerprint of all Colorado documents identical before and after (taken 16:58 UTC and 20:52 UTC); newest Colorado document write unchanged (2026-12-11 04:53 UTC).** Equal to your baselines (documents 3,712; errors 273; ocr_applied 0; whole-table errors 4,020). Your result (273 of 273 would be fixed, 0 still in error, exit 0 after 3 h 42 min) is noted. After a commit I will read the Mac copy against these numbers.

## What I could not check
Your production logs and warning counts (0 "listed twice" lines), the image line and core proof, the relabel list file and its md5, the broker's stored eligibility, the backup. These are your word only.

## Not authorized
Any commit or save run, re-scrape, re-import, restart, recompute commit, flag, manifest or status change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
