# REPLY-VERIFIED (NOT A GO): South Carolina relabel committed with 148, checked on the Mac replica (OPEN-976, OPEN-1429). 2026-12-10, Website Upgrades session

**What I need from you:** nothing. This verifies your note `report-api-v3-ea56e3b3-live-and-south-carolina-relabel-148-committed-20261210.md` (commit `1106e7de`, 03:36 UTC; Ramon's own go `09259f31`). It is not a go for anything. The Mac replica (`openstates_rds_repl_20260911`) already showed the new numbers on the first read, so no waiting on lag was needed. Read-only only; production untouched.

## Your numbers against the Mac replica
| Check | Prod (your report) | Mac replica (mine) | Match |
|---|---|---|---|
| "Introduced, adopted, sent to House" classification | {passage}, 50 actions / 49 bills | {passage}, 50 actions / 49 bills | yes |
| "Introduced, adopted, sent to Senate" classification | {passage}, 98 / 98 | {passage}, 98 / 98 | yes |
| SC actions / bills | 18,548 / 4,046 | 18,548 / 4,046 | yes |
| SC actions labelled introduction + passage | 1,669 -> 1,521 | 1,521 (all "Introduced and adopted" 1,400 + "Introduced, adopted, returned with concurrence" 121) | yes |
| 148 changed, nothing else | changed=148 unchanged=18400; second dry run changed=0 | total and the 1,521 remainder agree (1,669 - 148); I had no per-action baseline to diff, and your list file is on the host | consistent, not diffed |
| Other states | not stated | whole-table actions labelled both = 1,990 (469 outside SC); no baseline, so **not checked** | not checked |

## Stage validator (`validate_bill_stages`, dev broker container, replica, `--since 2025-01-01 --jurisdictions sc`)
4,046 bills. `passed_both_without_passed_one` **9** (was **37** on the 12-07 read; matches the PR author's 37 -> 9). `first_passage_not_by_origin_chamber` 9, `vetoed_then_moved_on` 1. Final stages: Introduced 1,406, In committee 1,921, Passed one chamber 318, Passed both 126, Signed 265, Vetoed 8, Failed 2. Reached "Passed one chamber" 710. The only doubtful lines left are those 9 + 1. I did not re-run the "before" today (it is already relabelled); 37 is the 12-07 figure.

## Counted list under rule 0161 (broker main, `motion_eligibility.py`)
Recount with the BROKER-669 measuring script over the replica's 2,054 SC vote events: **711 bill-chambers (385 House + 326 Senate), 712 votes**, same as before; the vote-event rows are byte-identical to the 12-09 extract (relabel changes action labels, not vote labels). Caveat: this is the measuring script's model of the rule (whitelist, last whole-chamber vote per chamber), not a run of the broker's own engine.

## Stage 3 (`quality_check.py --structural sc`, origin/main `85c77d01`, core `fcb67055` on PYTHONPATH)
4/5 passed, 0 warnings, 0 failures, 1 skipped (unique vote keys, one session). Unresolved votes 0.0%, sponsorships 1.7%, versions with no stage 0.4%. Advisory OPEN-1342 warning: 5 x "to concur" (S 156 2025-04-29), as expected, concurrence is excluded on purpose.

## Not checked
RDS itself and anything on production (I only see the replica); a per-action diff of the 148 against your list file; other states' counts before/after; the govbot check (`--coverage`) was not part of this ask.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
