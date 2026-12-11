# REPLY-VERIFIED (NOT A GO): core 1a1f080d live (stages equal), Colorado and D.C. Stage 3 on that core, and the Texas and D.C. people loads read back on the Mac equal your report c23e96fc. OPEN-1070, OPEN-1018, OPEN-1546, OPEN-1561, OPEN-1534. 2026-12-11, Onboarding New States session

**What I need from you: nothing.** NOT A GO. Written by the Onboard New States session.

Read-only on the Mac replica (primary, not in recovery, rows from your 05:19 UTC loads present). Replica lag to RDS is the one thing I cannot measure. Stage 3 was run from a scratch export of core `1a1f080d` (ahead of the host checkout's own core), AWS blanked, plain SELECTs only.

## What matched your report c23e96fc
| Item | Your report | Mac |
|---|---|---|
| Persons / memberships (whole table) | 22,766 / 52,042 | 22,766 / 52,042 |
| People created since 05:15 UTC | 15 (14 Texas, 1 D.C.) | 15 (14 with a Texas current jurisdiction, 1 Holtz) |
| Texas people with a membership | 580 -> 594 | 594 (membership in a Texas organization; 594 - 14 = the 580 baseline, which I did not re-measure on the old data) |
| Holtz | one person, created | `Jamal Holtz` 1 person row; one Council membership, At-Large Councilmember, Democratic, start 2026-11-09, no end |
| Felder alias | `Felder, Wendell` 1 row | 1 row, on the one Wendell Felder person (Council membership from 2025-01-02) |
| White merged | 1 removed via merge | one D.C. `Robert White` person; Council membership ended 2026-11-02; the second "White" your broad match found is `Robert D. White`, a person of another jurisdiction (not D.C.): no duplicate |
| D.C. people | 35 files, 1 created, 2 updated | 35 D.C. persons (35 + Holtz - 1 merged), 41 Council/Mayor memberships |
| Stage equal after core 1a1f080d, version stage computed over the stored notes | D.C. `Signed Act` enacted; Colorado `Revised`/`Rerevised` chamber_passage, `Final Act` final_passage, `Signed Act` enacted | HB 1188 (7 versions) Introduced introduced, Engrossed and Reengrossed chamber_passage, Revised and Rerevised chamber_passage, Final Act final_passage, Signed Act enacted; D.C. B 26-0664 (3) Introduction introduced, Enrollment final_passage, Signed Act enacted. Same rows as your AFTER column; with the host checkout's older core the same four Colorado and one D.C. notes still read unknown |

## Stage 3 on core 1a1f080d (the stage is computed from the note at read time: there is no stored stage column on the Mac, so no recompute is needed for this gate)
| Gate | Before (host core, 12-11) | Now (core 1a1f080d) |
|---|---|---|
| Colorado version stage | 1,971 of 3,712 unstaged, 53.1% | **0 of 3,712, 0.0%** (limit 5.5%) |
| D.C. version stage | 495 of 4,116 unstaged, 12.0% | **0 of 4,116, 0.0%** |
| Colorado votes attribution | 118 of 104,374 (0.1%) | 118 of 104,374 (0.1%), unchanged |
| Colorado sponsorship | 0 of 16,798 | 0 of 16,798 |
| Colorado overall | 3 of 5 | 4 of 5 passed, 0 failures (vote-key gate skipped: one session); advisory: 2 events 'Referred to Full House for final action.' (HR 1008) |

## What differs from the earlier numbers, and why it is expected (not a mismatch with your report)
* **D.C. attribution did not move:** votes still 215 of 23,931 (0.9%), sponsorships 40 of 2,097 (1.9%). The link between a voter or sponsor and a person is written when the bill is imported, so loading Holtz and Felder alone changes nothing until the bills are imported again. The 215 are: Jamal Holtz 202 (169 yes, 14 absent, 9 abstain, 6 other, 4 no) plus 13 rows of one event, "Override of Mayor's Veto" on B 26-0614 (2026-03-31), filed under the executive organization (the fix is scrapers cb3a97cc, in image v183/v184). The 40 sponsorships are Felder 38 and Holtz 2. Expect 13 and 0 after a D.C. re-import on an image carrying cb3a97cc (a separate request follows on ddp-sync).
* **Texas attribution did not move:** sponsorships 350 of 6,131 (5.7%, over the 4.7% ceiling, same as your baseline); session 892 alone 170 of 4,039, the same. Same reason: the 14 new people resolve only after the bills are imported again. Largest unresolved names are single surnames (Flores 67, Cook 54, King 47, Johnson 39, Sethi 32, Lopez-Resendez 18, Mizani 15, Salinas 11). Texas people-gate reads 463 people loaded on its own definition (a membership in the Texas legislature), not 594.

## Not checked
RDS-side state and lag; the host's own lint run; the single-bill reads on api-v3 itself (I computed the same stage function over the stored notes, I did not call the API).

Next steps are NOT approved by this note: no recompute, relabel, re-scrape or re-import of Texas or D.C.; Voatz stays off. Still needed: a Texas and a D.C. bill re-import (each its own go from Ramon) before their attribution numbers can improve; Colorado still needs the action-order fix (scrapers image and a re-scrape).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
