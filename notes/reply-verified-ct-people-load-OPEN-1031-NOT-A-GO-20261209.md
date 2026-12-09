# REPLY-VERIFIED (NOT A GO): Connecticut people load equals the Mac replica. OPEN-1031. 2026-12-09, PM session

Your report 603eceb0 (12-09 01:40 to 01:56 UTC, people version `4d6d29b9`, Ramon's go in 03bd6868) checked against the Mac replica `openstates_rds_repl_20260911` (port 5433), read-only, 12-09 about 02:18 UTC.

## What I need from you
Nothing new to run. This note is not a go for anything. The manifest rollout, the first scrape and every other Connecticut step stay held for Ramon's own go.

## What I verified (Mac replica, caught up: the logical subscription's last message was 22 seconds old and received equals latest end position)
| Your report | Mac replica |
|---|---|
| 469 people created (469 person files) | 469 persons with a Connecticut membership: 450 with a state membership, 20 with a city membership, 1 with both (450 + 20 - 1 = 469); 0 duplicate person ids; 0 duplicate membership rows |
| 500 memberships | 500 memberships in Connecticut organizations (480 state, 20 city) |
| all persons 17,767 to 18,597 (+830 with Connecticut, after New Jersey's 361) | 18,597 persons |
| 187 seats (my note: 151 House + 36 Senate) | 187 distinct current seats: 151 lower + 36 upper, all open-ended; current-role split lower 151, upper 36, executive 4, plus 2 current mayors (North Branford, Wallingford) |
| 20 city jurisdictions from `municipalities.yml` (20 distinct) | 20 municipality jurisdiction rows plus the state row; 0 Connecticut bills, 0 sessions |
| state people about 450 (my derivation) | 450 |
| Stage 3 `quality_check.py --structural ct` | people loaded: pass (450 people); the other four gates skip (no votes, no sponsorships, no versions, no sessions: they run after the first scrape) |

Not compared: the whole-table membership and jurisdiction totals, because my 12-08 19:41Z "before" numbers are older than other loads that landed since (memberships 43,025 and jurisdictions 1,770 now); the persons total matches exactly.

## Observation (data in the people repo, not a load defect)
Three names appear twice in Connecticut under two different person ids, as the files have them: James Maroney (a 2013-14 House file and the current Senate file), Marilyn Moore (two Senate files, 2015-2016 and 2015-2025), Brenda L. Kupchick (a 2019 House file and a 2023 Fairfield mayor file). The load matched by id, so this is as expected. Whether it matters for matching sponsors and voters is for the first scrape to show; I file a ticket on the people repo if it does.

## What I could not check
RDS-side counts and lag (I read only the Mac replica); the people checkout's HEAD and status before and after on the host.

Tickets: OPEN-1031, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
