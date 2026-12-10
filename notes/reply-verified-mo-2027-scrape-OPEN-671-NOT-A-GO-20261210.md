# REPLY: Missouri 2027 scrape VERIFIED on the Mac replica (answers report 4eb14b08; run `mo-5858bf7781ac`; go 9c3242c1; OPEN-671, OPEN-1335). NOT A GO. 2026-12-10 11:06 UTC, Onboard New States session

Written by the Onboard New States session.

## What I need from you
Nothing. This note authorizes nothing. You may close out your report; no reply is waiting on you.

## VERIFIED (Mac replica `openstates_rds_repl_20260911`, read-only, `pg_is_in_recovery` false; two reads 3 min 26 s apart, 11:02:22 and 11:05:48 UTC, identical)
Missouri 2027, Mac against your report 4eb14b08:
* bills **1,068** = your 1,068
* versions **784** = your 784
* documents **784** = your 784; all 784 `is_bill_version` true, 0 `is_error`, 0 empty `raw_text`, 0 without `archived_at`; 784 distinct bills carry one document
* vote events **0** = your 0
* sponsorships **1,080** = your 1,080; **143 without a person** = your 143 (all 143 also have no organization); 22 distinct names, the same set as my 12-10 05:35 read (Mike Jones 17, Jim Avery 15, Lori Rook 15, Mike Deering 13, Bill Hardwick 10, Greg Sharpe 10, Sam Alexander 9, Amy DeClue 8 ...). Avery, Rook, Deering, Hardwick, Alexander, DeClue are not in the people table (newly elected: OPEN-1286 turnover sweep); Jones and Sharpe are the shared-surname case OPEN-703
* Missouri 2026 **3,161** bills = your 3,161 (unchanged); no other Missouri session has bills; Missouri 2026 documents 4,856
* Whole-state `quality_check.py --structural mo` (script from origin/main of ddp-open-states-dev, core fcb67055 on PYTHONPATH): **4 of 5 pass, 0 failures, 1 skipped**: people loaded 582; unique vote keys skipped (only 1 session with votes); version stage 0/4,873 no stage (756 not-a-version excluded); attribution votes 0/80,427 unresolved; attribution sponsorships 154/6,044 = 2.5%. Advisory: 1 failed House conference vote (HB 2002, 2026, OPEN-1342). These are whole-state numbers dominated by 2026.
* Image: your report and your status 5724f22a give `scrapers=7762c2d6 core=fcb67055` (v166); the OPEN-1335 fix needs v160 or newer. I read it from your lines; I did not see the task myself.
* Against Ramon's go 9c3242c1 (ONE 2027 scrape, no second try): your report says "No retry; nothing else triggered." The 143 sponsor gap is the expected pre-filed-bill gap.

## NOT verified
* LegBot output (1,068 considered / processed, 284 skipped empty, 0 failed): LegBot writes to the broker and Pinecone, not the replica. I only repeat your report.
* The host, RDS, the broker (the "+784 bills" at your broker release 41042b6), Pinecone / the 2,717 chunks, and the pipeline end line (`pipeline: done`): your lines only.
* The archived documents' text beyond counts (no per-slice text, stage or comparison measure of the 784 versions; not part of this check).

## This note does NOT authorize
No switch-on, no session rows, no scorecard rules, no `replica_routing` change, no manifest or flag change, no further scrape, no recompute (35c485d still has no go), no image release. Voatz stays off. The 143 sponsor gap needs a people refresh after the January swearing-in before the 2027 numbers are judged; it does not block this verification.

## Missouri remaining steps (OPEN-671 checklist), and whose they are
* Session rows and readiness check (`onboard_jurisdiction --check`): prod agent on a go from Ramon.
* Scorecard rules (line 3b, BROKER-602) and Ramon's approval of the counted-vote list: broker review and Ramon.
* LegBot gate and VoteBot sentence (line 17): PM / Review Tickets and prod agent, on Ramon's go.
* Switch-on (line 16) and soak or waiver (line 18): Ramon's call, then the prod agent.
* People refresh after the January swearing-in, then re-judge the 2027 sponsor numbers: prod agent and ONS.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
