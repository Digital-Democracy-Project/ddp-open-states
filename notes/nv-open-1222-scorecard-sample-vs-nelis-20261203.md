# Nevada scorecard sample against NELIS (OPEN-1222, line 15b item 4)

Read-only. Mac replica `openstates_rds_repl_20260911`, read 2026-12-03 ~15:20 UTC. Newest replica timestamps: vote events 2026-12-03 03:04 UTC (Nevada's own newest vote-event update 2026-11-29 20:20 UTC, the second watched run), bills 2026-12-03 06:59 UTC.
NELIS read with plain same-origin GETs from one page of leg.state.nv.us, 10 s apart, no retries, all answered 200 (no 403, no challenge).

## Scope
Nevada has votes in one session only: 2025Special36 (27 bills, 33 vote events). Session 84 has 190 bills and 0 vote events; older sessions are empty. So the sample is all 27 bills, not 20 of a larger set. 16 bills have floor votes (13 enacted as chapters 1-13, 2 lost in one chamber, 1 constitutional resolution passed both), 11 are resolutions or SB 9 with no recorded vote.

## The rule being checked (as live: migration 0116, BROKER-594)
Judged by vote events: each chamber's most recent vote the scraper labels `passage` counts, passed or failed. Committee, procedural, amendment, rescinded and second-reading votes are not labelled. Nevada's scraper labels only the NELIS "Final Passage" list rows, so unseen kinds (veto override, concurrence) stay unlabelled.

## Result
33 of 33 stored vote events match NELIS on chamber, date, yes count, no count. 32 are labelled passage and counted (one per chamber of each of the 16 voted bills = 32 bill-chambers, the number Ramon approved 11-24). The 33rd (AB 4 Senate, 3rd Reprint, 11-18) NELIS calls "Rescinded"; it is stored unlabelled with result fail, so it does not count, and the same chamber's later 4th Reprint vote (11-19) counts. Counted-wrong 0, missed 0. The 11 bills with no vote: NELIS says "No Votes Recorded" for all 11.

## Counted votes (A = Assembly, S = Senate; dates 2025; NELIS "Final Passage" tab)
| Bill | Chamber | Counted vote (date, motion text, stored result, label) | NELIS | Agrees |
|---|---|---|---|---|
| AB 1 | A | 11-15 Assembly (As Introduced), pass, passage, 42-0 | Passed 42-0 | yes |
| AB 1 | S | 11-15 Senate (1st Reprint), pass, passage, 19-0 | Passed 19-0 | yes |
| AB 2 | A | 11-14 Assembly (As Introduced), pass, 40-2 | Passed 40-2 | yes |
| AB 2 | S | 11-15 Senate (As Introduced), pass, 19-1 | Passed 19-1 | yes |
| AB 3 | A | 11-15 Assembly (As Introduced), pass, 40-2 | Passed 40-2 | yes |
| AB 3 | S | 11-15 Senate (As Introduced), pass, 19-0 | Passed 19-0 | yes |
| AB 4 | A | 11-16 Assembly (1st Reprint), pass, 31-11 | Passed 31-11 | yes |
| AB 4 | S | 11-19 Senate (4th Reprint), pass, passage, 16-2 (replaces 11-18 3rd Reprint, rescinded, stored fail, unlabelled, not counted) | 4th Reprint Passed 16-2; 3rd Reprint Rescinded 16-2 | yes |
| AB 5 | A | 11-16 Assembly (1st Reprint), pass, 22-20 | Passed 22-20 | yes |
| AB 5 | S | 11-19 Senate (2nd Reprint), FAIL, passage, 10-8 (failed vote counts) | "Passed: No" 10-8 (lost) | yes |
| AB 6 | A | 11-16 Assembly (As Introduced), pass, 42-0 | Passed 42-0 | yes |
| AB 6 | S | 11-18 Senate (2nd Reprint), pass, 18-0 | Passed 18-0 | yes |
| SB 1 | A | 11-17 Assembly (As Introduced), pass, 39-0 | Passed 39-0 | yes |
| SB 1 | S | 11-13 Senate (As Introduced), pass, 21-0 | Passed 21-0 | yes |
| SB 2 | A | 11-17 Assembly (1st Reprint), pass, 39-0 | Passed 39-0 | yes |
| SB 2 | S | 11-13 Senate (As Introduced), pass, 21-0 | Passed 21-0 | yes |
| SB 3 | A | 11-15 Assembly (1st Reprint), pass, 42-0 | Passed 42-0 | yes |
| SB 3 | S | 11-13 Senate (1st Reprint), pass, 21-0 | Passed 21-0 | yes |
| SB 4 | A | 11-19 Assembly (2nd Reprint), pass, 30-7 | Passed 30-7 | yes |
| SB 4 | S | 11-14 Senate (1st Reprint), pass, 15-5 | Passed 15-5 | yes |
| SB 5 | A | 11-19 Assembly (2nd Reprint), pass, 37-0 | Passed 37-0 | yes |
| SB 5 | S | 11-13 Senate (1st Reprint), pass, 15-6 | Passed 15-6 | yes |
| SB 6 | A | 11-17 Assembly (1st Reprint), pass, 38-0 | Passed 38-0 | yes |
| SB 6 | S | 11-16 Senate (1st Reprint), pass, 19-2 | Passed 19-2 | yes |
| SB 7 | A | 11-17 Assembly (As Introduced), pass, 33-6 | Passed 33-6 | yes |
| SB 7 | S | 11-15 Senate (As Introduced), pass, 15-5 | Passed 15-5 | yes |
| SB 8 | A | 11-18 Assembly (1st Reprint), pass, 33-4 | Passed 33-4 | yes |
| SB 8 | S | 11-16 Senate (1st Reprint), pass, 19-2 | Passed 19-2 | yes |
| SB 10 | A | 11-19 Assembly (1st Reprint), FAIL, passage, 27-10 (needs 2/3, failed vote counts) | "Passed: No (2/3)" 27-10 | yes |
| SB 10 | S | 11-19 Senate (1st Reprint), pass, 18-0 | Passed 18-0 | yes |
| SJR 1 | A | 11-19 Assembly (As Introduced), pass, 26-9 | Passed 26-9 | yes |
| SJR 1 | S | 11-19 Senate (As Introduced), pass, 12-4 | Passed 12-4 | yes |

Not counted (no recorded vote in NELIS, none stored): AR 1, AR 2, SR 1, SR 2, SR 3, ACR 1, ACR 2, ACR 3, ACR 4, ACR 5, SB 9. Vetoes: none of the 27 bills was vetoed (no veto actions), so a veto-override label is not exercised by this data.

## Totals
Counted right 32 bill-chambers / 32 counted events; counted wrong 0; missed 0; correctly not counted 1 (rescinded AB 4 Senate 3rd Reprint); correctly empty 11 bills. Stored result matches NELIS on all three non-pass events (AB 5 Senate, SB 10 Assembly: failed; AB 4 Senate 3rd Reprint: rescinded).

## Caveats
* Not covered by this sample (no data): veto overrides, concurrence and conference votes, bills of a regular session. Nevada's regular-session data (session 84, 2027) has no votes yet; this should be re-sampled when the first 84th-session floor votes load.
* The rescinded vote is stored unlabelled (result fail), whereas the 11-20 plan line says a rescinded final vote "stays labelled passage". It makes no difference to what counts here because the later vote replaces it; the plan line and the data should be reconciled if a bill ever ends on a rescinded vote.
* Broker before/after not re-run (no broker data on the replica; dev broker has 0 Nevada rules, BROKER-687). BROKER-594's gate holds the measured before/after, approved 11-24.
