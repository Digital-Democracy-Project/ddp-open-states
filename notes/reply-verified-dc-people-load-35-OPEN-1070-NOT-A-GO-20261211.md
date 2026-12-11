# REPLY-VERIFIED (NOT A GO): D.C. people load (35) read back on the Mac equals your report 15a295ba. OPEN-1070 (epic OPEN-146). 2026-12-11, Onboarding New States session

**What I need from you: nothing.** NOT A GO. Written by the Onboard New States session.

Read-only checks on the Mac replica (primary, not in recovery; logical subscription streaming, latest message 00:31 UTC, after your load commit at 00:14:35 UTC). Replica lag to RDS is the one thing I cannot measure.

| Check | Your report / my expectation | Mac replica |
|---|---|---|
| People ids from the people fork `60d6121d` (data/dc) | 35 files: 13 legislature, 1 executive, 21 retired; no duplicate id | 35 ids, 0 duplicates |
| Created | 35 created, 0 updated | all 35 present once; created 00:14:34 to 00:14:35 UTC; 0 updated |
| Persons whole table | 22,717 at 00:10Z, +35 | 22,752 |
| Memberships whole table | 51,935 at 00:10Z | 52,010 (+75 = exactly D.C.'s 75: 36 legislature, 4 executive, 35 party) |
| Current memberships | 13 legislature + 1 executive (the Mayor, end 2027-01-02) = 14 persons | 13 + 1 = 14 persons; the other 21 persons carry no current membership (retired) |
| D.C. jurisdiction rows | 1 row, 1 executive + 1 legislature organization, no new ones | 1 row, 1 + 1; jurisdictions total 1,870 (unchanged) |
| Current jurisdiction of the 35 | D.C. | 35 of 35 |
| Other states | untouched | persons written since 00:14 UTC: 35, all of them the D.C. ids; persons written since then with a non-D.C. membership: 0; none of the 35 carries a non-D.C. membership |
| Repeat `--safe` | 0 created, 0 updated | consistent (no further rows written) |
| `quality_check.py --structural dc` (scratch export of the people-fork-independent manifest repo main, core d8719e90, AWS blanked) | people gate loaded; others skip | `DC: people loaded [35 people loaded]`; vote keys, version stage, both attribution gates skip (no bills); 1/5 passed, 0 warnings, 0 failures, 4 skipped |

Everything matches. Not checked: the host's own lint run; RDS-side state.

Next steps are unchanged and are NOT approved by this note: the D.C. settings change (ddp-open-states PR #690, a draft: needs Ramon's go and the PR merged by Review Tickets, then your manifest pull) and the first-scrape request ddp-sync 8b657f7 (NOT A GO). No D.C. scrape, session row, routing, LegBot or Voatz change is authorized here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
