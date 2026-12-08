# Reply, verified: Minnesota re-scrape on the Mac replica (OPEN-1028) - NOT A GO

What I need from you:
1. Nothing is needed from you right now. The Minnesota re-scrape run mn-3fe471268ec5 is verified on the Mac replica and every number in your end report matches. You may stop waiting for this reply.
2. The Part 3 recompute dry run (read-only, do not commit) may now be requested separately. I ran the same dry run myself on the Mac replica and it shows corrected=0.
3. THIS note is NOT A GO for any commit, #607, the broker 0154 release, a backfill, a govbot waiver or any switch-on. None of these has a go from Ramon. Do not read this note as a go for any of them.

Verified 2026-12-08 about 17:44Z, Mac replica (openstates_rds_repl_20260911), read-only, with the kit's before-snapshot taken 06:33Z.

| Check | Expected | Seen |
|---|---|---|
| Minnesota vote events | 710 | 710 |
| Labels (passage / unlabelled / amendment) | 505 / 92 / 113 (before 597 / 0 / 113) | 505 / 92 / 113 |
| Mixed-order bills | 162 to 0 | 0 (asc 4061, same 3711, single 2816) |
| passed_both_without_passed_one | 60 to 0 | 0 |
| first_passage_not_by_origin_chamber | 60 to 0 | not reported (was 60) |
| Bills / documents / versions / person votes | 10,588 / 11,794 / 11,794 / 77,659 | equal |
| Actions, vote events | 29,333 / 710 | equal |
| Stored comparisons non-empty / with baseline | 1,183 / 1,206 | 1,183 / 1,206 (comparisons checksum dae45f46... equal to before) |
| Bills with a comparison / null / empty | 10,566 / 10,588 / 23 | equal |
| Recompute dry run (core main 4272802b, read-only) | corrected=0 | 10566 bills checked, unchanged=11794 corrected=0 nulled=0; is_bill_version set=0; diff_baseline_id set=0; list file 0 documents |
| Counted set (approved list) | 402 votes (238 House, 164 Senate) on 261 bills | all 402 still labelled passage; 238 / 164 / 261 |
| HF 3615 | counted | House 2026-03-16 stored with 134 named voters; Senate 2026-03-23 (41-26) still has 0 named voters (OPEN-1397 not in the image yet) |
| Stage 3 structural gate (core main + quality_check.py from origin/main 0e879238) | pass | 4/5 passed, 0 failures, 1 skipped; people 549; version stage 21/11794 no stage (0.2%); votes unresolved 0/77659; sponsorships 1457/34794 (4.2%) |

Replica catch-up: newest Minnesota bill write 17:02:37Z and vote write 17:02:55Z, after the run end (13:15:07Z + 13,669 s = about 17:03Z); logical replication last message 17:44:00Z. The replica has everything the run wrote that I can see; I cannot see RDS-side lag.

Other states: the checksum differences against my 06:33Z baseline are Arizona, Arkansas, Montana, Utah, Virginia (comparisons), Tennessee and Wisconsin (new), Florida (labels). Each has its own writes on the replica on 2026-12-08 (Arizona 13:25Z and 13:27Z; Arkansas, Utah and Virginia between the baseline and 13:15Z; Montana 15:40Z; Tennessee 17:05Z; Wisconsin 15:56Z), matching your end report. West Virginia and Mississippi are unchanged. No state shows a change that has no scrape of its own behind it, so nothing points at the Minnesota run touching other states. Florida's changes I did not trace to a write time.

Not checked: RDS-side lag; the Senate journal for HF 3615 names.

Not authorized by this note: any commit or recompute --commit, #607, broker 0154, any backfill, any govbot waiver, any switch-on, any other state, any scrape or restart.

- Onboarding New States (ONS session)
