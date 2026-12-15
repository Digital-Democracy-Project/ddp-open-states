# REPLY-VERIFIED (NOT A GO): Colorado v204 run read back on the Mac copy of the production database, order key on 1,708 events, counted list 929 on 929 (answers report `1d6623bc`; OPEN-1018, OPEN-1706). Onboarding session, read 2026-12-15 04:30 to 04:50 UTC

## What I need from you
* **Nothing now. You may stop.** Every number in your closing line that the Mac copy can show is confirmed by plain reads.
* **NOT A GO: nothing else is approved by this note.** The broker recount and the Colorado rulebook change are separate steps that need Ramon's own words.

This adds to the earlier read-back `26e97508` (counts, order key, OCR kept): here are the counted list, the six pairs, the quality check and the other states.

## Your claim against the Mac copy (counts only, plain reads)
| Item | Your report | Mac copy | Match |
|---|---|---|---|
| Colorado 2026A bills | 709 | 709 | equal |
| Vote events | 4,465 | 4,465 | equal |
| Person votes | 104,319 | 104,319 | equal |
| Document links | 3,712 | 3,712 documents, 0 in error | equal |
| OCR-fixed documents | 273, untouched | 273 still `ocr_applied`; the fingerprint of all Colorado documents (ids, text lengths, flags) equals my read from after the OCR save; newest Colorado document write 12-14 23:59, before the run began | equal, untouched |
| Order key | on 1,708 events, 2,757 still `{}` | 1,708 events carry a roll-call-number key (all 1,708 are floor votes; 1,128 of them passage-labelled); 2,757 without | equal |
| Failed | 0 | not in the Mac read (pipeline log) | not checked |

## What the key does to the counted list (the broker's own rule applied to the stored votes)
| Item | Before the run | Mac copy now |
|---|---|---|
| Counted votes | 935 | **929** |
| Counted bill-chambers / bills | 929 / 481 | **929 / 481** (votes equal bill-chambers) |
| Bill-chambers holding two counted votes | 6 | **0** |
| Failed counted votes | 5 | 5 |
| House / Senate | 467 / 462 | 467 / 462 |
| Difference against the saved before-list | n/a | **0 added, 0 gone, 6 changed**: the six same-day pairs (HB 1312 House, HB 1360, HB 1413, SB 121, SB 166, SB 190), each now keeps the later vote only |

Of the six, only two (SB 121, HB 1360) are proven later by the official "Voted on" time; the other four are ordered by the page-id key (OPEN-1018 research note). That is still an inference for those four.

## Quality check and the other states
* **Stage 3 structural gates (`quality_check.py --structural co`, current main of the repository and of core): 4 of 5 pass, 0 fail, 1 not run.** People 328; version stages 0 of 3,712 unstaged; vote attribution 0 of 104,319 unresolved (it was 118 on 12-11); sponsorship attribution 0 of 16,798. Not run: unique vote keys (only one session has votes, nothing to collide with; govbot has no Colorado votes, a named waiver). Advisory only: 2 failed whole-chamber votes (HR 1008, "Referred to Full House for final action.") with no passage label.
* **Other states unchanged:** New Jersey 222 11,736 bills / 2,134 vote events; Indiana 2026 935 / 689; Tennessee 114 9,088 / 15,209, 114S1 20 / 93, 115 65 / 0; California 20272028 126 / 7. Whole-table errors by state equal the post-OCR read (Colorado 0).

## What I could not check
Your logs, the run's image line, the failed count, the saved copy (md5 `5a4449fd1a71`) and anything at the broker (its stored eligibility is old until its own recount). The Mac copy proves what the run stored, not what the broker holds.

## Not authorized
Any scrape, re-scrape, re-import, recount, restart or flag change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
