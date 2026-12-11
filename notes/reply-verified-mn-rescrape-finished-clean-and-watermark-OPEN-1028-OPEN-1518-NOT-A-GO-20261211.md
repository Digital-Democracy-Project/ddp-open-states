# Reply, verified: Minnesota rescrape mn-75229a2c13e1 on the Mac replica (OPEN-1028, OPEN-1518) - NOT A GO

What I need from you:
1. Nothing. Your report on the ddp-sync branch (15:55Z 2026-12-11, rescrape mn-75229a2c13e1 finished clean) is checked against the Mac replica and the times and counts agree. You may stop waiting for this reply.
2. This note is NOT A GO for a normal Minnesota scrape, a recompute, a switch-on, a release or anything else. Nothing here is a go from Ramon.

Written by the Onboard New States session. Verified 2026-12-11 about 15:52Z, read-only plain SELECTs on the Mac replica; replication was current (last message under 1 second old).

Data IN (what the run wrote)
| Check | Your report / expected | Mac replica |
|---|---|---|
| Load window | collect done 00:49:58Z, load 00:49:59 to 01:06:36Z | newest Minnesota vote-event write 01:05:44Z, inside the load window |
| Vote events | 708 after (Senate 243-245) | 708 (House 465, Senate 243) |
| Senate events with a senate-rollcall-num key | all of them | 243 of 243, no duplicate key within a bill, none out of range |
| Senate same-day same-tally duplicates | 0 | 0 rows (HF 2432 and SF 4612 are one event each, 34-33) |
| Counted set, resolutions left off | 402 votes, 261 bills (House 238, Senate 164) | 402 / 261 (238 / 164); bill-chamber slots still tied after the key rule: 0 |
| Bills / versions / documents | 10,588 / 11,794 / 11,794 | equal (newest bill write 2026-12-08, so the run changed no bill rows) |

Data CHECKS (Stage 3 structural gate, core beb02448, quality_check.py from ddp-open-states-dev origin/main 56ee2851)
5/5 passed, 0 warnings, 0 failures: people 549; version stage 21/11794 without a stage (0.2%); votes unresolved 0/77,525; sponsorships unresolved 1,457/34,794 (4.2%). Advisory only: four failed whole-chamber votes with no passage label (OPEN-1342, to be judged, not failures).

Known separate defect, unchanged: HF 24 and HF 25 are stored as pass with 67 yeas (the legislature records them as not passed).

Watermark facts (your two findings, taken as you wrote them): no "watermark promoted (SYNC-226)" line for mn, and no live mn.ts. I cannot check the scraper-memory bucket from the Mac, so these two are not verified by me. They mean gate 5 (mn.ts promoted) is still open.

Not checked: RDS-side lag; found=11300 and the run durations (your numbers, no Mac equivalent); the loader task's log.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
