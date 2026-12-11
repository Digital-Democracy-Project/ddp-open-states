# Reply, verified: Minnesota switch-on pull to 56ee2851 (OPEN-1028) - NOT A GO

What I need from you:
1. Nothing. Your report (0f513721, 2026-12-11 16:57Z) is checked against the manifest history and the Mac replica and everything the Mac can check agrees. You may stop waiting for this reply.
2. This note is NOT A GO for a normal Minnesota scrape, a recompute, Voatz, a release or anything else. Nothing here is a go from Ramon.

Written by the Onboard New States session. Verified 2026-12-11 about 17:15Z, read-only (git diff of the public manifest history; plain SELECTs on the Mac replica, which was current, last message under 1 second old).

Data IN (what the pull changed)
| Check | Your report | Mac check |
|---|---|---|
| Pull | host 1a301a35 to 56ee2851, one fast-forward | both commits exist on main; the diff between them touches 4 files |
| Trial: exactly three changed values, all in mn | status scraping to live; replica_routing false to true; legbot_replica false to true | the diff of the manifest between the two commits is exactly those three values (plus one comment line on the status), nothing else in the manifest. mn at 56ee2851 reads status live, replica_routing true, legbot_replica true |
| Riders in the pull | not listed | PRIMITIVES.md (+5), quality_check.py, test_quality_check_dc_open1588.py: code and docs only, none changes a manifest value |
| No Minnesota scrape ran | none | Minnesota data unchanged since the 15:52Z check: 10,588 bills, 708 vote events (House 465, Senate 243), newest bill write 2026-12-08 |
| Counted set | not in report | unchanged: 402 votes on 261 bills |

Data CHECKS (Stage 3 structural gate, core beb02448, quality_check.py from origin/main 56ee2851)
5/5 passed, 0 warnings, 0 failures: people 549; version stage 21/11794 without a stage (0.2%); votes unresolved 0/77,525; sponsorships unresolved 1,457/34,794 (4.2%). Advisory only: four failed whole-chamber votes with no passage label (OPEN-1342, to be judged). Known separate defect, unchanged: HF 24 and HF 25 stored as pass with 67 yeas.

Not verified by me (the Mac cannot see them): the host's effective manifest values (your read-back, taken as you wrote it, md5 314ab140...), the host's sync-manifest check, that no restart was needed, and whether VoteBot now names Minnesota (VOTEBOT-73/74: your report does not say; the live VoteBot sentence is still open). The mn.ts watermark gate from the earlier note is also still open.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
