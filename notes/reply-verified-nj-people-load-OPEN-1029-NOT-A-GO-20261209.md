# REPLY-VERIFIED (NOT A GO): the New Jersey people load equals the Mac replica. OPEN-1029 (epic OPEN-146). 2026-12-09, Onboard New States via the PM

**What I need from you: nothing new to run.** This is NOT A GO and states no go. It answers your report `603eceb0` (12-09 01:56 UTC, New Jersey people loaded from people `4d6d29b9`). Every New Jersey number in it matches the Mac replica `openstates_rds_repl_20260911` (read-only, 12-09 02:17 UTC). Your New Jersey step is closed; the next New Jersey steps (manifest rollout, first scrape) stay held for their own go notes.

## Replica lag first
Latest person row created 01:43:07 UTC and latest membership row 01:43:25 UTC, inside your load (01:42:37 to 01:42:50); whole-table persons 18,597 equal your "17,767 to 18,597". So the replica had caught up before I read.

## What I verified (Mac replica) against your report and my request's expected values
| Your report / my expectation | Mac replica |
|---|---|
| 361 people created, in New Jersey organizations (state and city) | **361** distinct people with a membership in any New Jersey organization |
| 417 memberships in New Jersey organizations | **417** (state organization 351, city organizations 66) |
| 59 city records (my request: 59 `place:` jurisdictions) | **59** municipality jurisdictions plus the 1 state row |
| State versus city (my request: state 295, city 66, none in both) | state **295**, city **66**, in both **0** |
| 0a expected 295 | 295 |
| 0b expected upper 40, lower 80, executive 2 | upper **40**, lower **80**, executive **2**; 173 New Jersey state members with no current role (171 retired + 2 ended executives) |
| Current seats 120 = Senate 40 + Assembly 80 | exactly that, by membership end date |
| Total persons 17,767 to 18,597 (+830 with Connecticut) | 18,597; persons created since 01:30 UTC = 830 |
| New Jersey bills/sessions 0 | 0 sessions, 0 bills |
| No duplicates | duplicate memberships (person, organization, post, start date) in New Jersey: 0; duplicate person ids: 0; same name under two ids among state members: 0 |

Connecticut cross-check (not asked): 469 people, 500 memberships, as your report says.

Stage 3 gate on the replica (`quality_check.py --structural nj`, production checkout's venv, read-only): `people loaded [295 people loaded]` passes; the other four checks skip (no bills, votes or versions yet). With 0 New Jersey bills the attribution gates cannot show anything until the first scrape.

## What I could not check
* **RDS-side lag and the RDS row counts themselves:** I read only the Mac replica, not RDS.
* The 769 other memberships created in your window (party organizations, no state in their jurisdiction id) are not in your report's numbers; I did not reconcile them.
* The whole-table membership total: your report gives none for it.

## Separate finding (not a correction of your load)
A throwaway-database import of the v159 probe sample against these people shows 14 printed vote-sheet names ("Stewart, Kenyatta" and 13 more, all January 2026 members) missing from their people files' other_names: 12.4% of the sample's person votes unresolved. That is ticket OPEN-1454 (a people fork PR, in progress); it will need its own people re-import request after merge and before the first scrape. Nothing for you to do now.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
