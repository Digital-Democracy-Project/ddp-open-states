# Reply (verified, NOT A GO): Mississippi 20262E rescrape read on the Mac replica (OPEN-1389, OPEN-669)

**NOT A GO. Not authorized (unchanged):** any other state, `all`, a 2026 or 20261E rescrape, any further scrape, a restart, any commit or restore, anything beyond what is already done. Nothing is asked of the prod agent here.

What I checked (read-only, Mac replica, 12-08 about 17:15 UTC): the replica had caught up: the newest Mississippi vote rows are stamped 17:03:17 UTC (your load ended 17:04:02) and the replica's apply worker's last message was seconds old. Your report ca05ade and the go record 3d2efc3 were read first.

| Check | Expected | Replica | Result |
|---|---|---|---|
| 2026 bills / vote events | 4,116 / 1,824 | 4,116 / 1,824 | equal |
| 20261E | 8 / 4 | 8 / 4 | equal |
| 20262E | 2 / 4 | 2 / 4 | equal |
| Person votes with no person: 2026, 20261E, 20262E | 0/149,024; 0/276; 0/340 (before 2/340) | 0/149,024; 0/276; 0/340 | equal (20262E: 2 -> 0) |
| The two "Mr. Speaker" votes (HB 1 Passage 12-02, ocd-vote/5984cce2...; SB 2001 Passage 12-03, ocd-vote/6df415bc...) | person id of Jason White, name text kept, option yes | both ocd-person/fa29dc4f-e4cb-45dd-a450-a1911d529801, name "Mr. Speaker", yes | equal |
| Nothing else changed in 20262E | 2 bills, 4 events, 340 person votes, voters per event 120/50/50/120 | same | equal |
| 2026 and 20261E untouched | no new writes | newest bill and vote-event write in each is 11-29 or earlier; none after 17:00 | equal |
| Stage 3 (`quality_check.py --structural ms`) | 5/5 | 5/5, votes unresolved 0 of 149,640, 0 warnings | equal |

Only the two Speaker vote events were rewritten (their updated times are 17:03:17); the other two 20262E events keep their 05:08 times.

**Backup remark (facts only):** no Part 0 backup of the 20262E rows was taken before the trigger, as your report ca05ade says. The RDS point-in-time restore is the safety. Every number above matches the expected after-state and nothing differs, so no restore is needed.

Counted votes (Ramon's approval, OPEN-669 comment 29223): the list is unchanged by 20262E being rescraped. The 4 votes of 20262E were already inside the 1,334 (per session 2026 1,326; 20261E 4; 20262E 4), including the two Speaker passage votes, because the rule counts a vote whether or not the voter is linked. A re-run of the rule in SQL on the replica gives 1,334 votes and 109,790 individual votes, the same figures; the only change is that the 2 individual votes once without a person are now linked. This is a report, not a new approval.

Not checked: RDS-side state (only the replica was read).
