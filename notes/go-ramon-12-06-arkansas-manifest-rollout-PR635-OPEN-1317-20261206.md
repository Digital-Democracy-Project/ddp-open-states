# GO (Ramon's own words, quoted by the PM session): Arkansas manifest change, PR #635 (OPEN-1317), then ONE ddp-open-states manifest rollout

Ramon, 12-06 ~01:50 UTC, PM terminal pop-up. Question: which states should the PM prepare go notes for (small manifest changes, each already a held draft, all passing their checks)? His answer (verbatim, the list he ticked): "Arkansas: go live (22 pre-filed bills), Nevada: LegBot summaries on, Tennessee: start scraping, \"Maine, Oklahoma, Iowa: LegBot summaries on\"", and in his own words: "we don't need to wait for sunday.  a restart doesn't affect scrapers running on fargate".

## What is approved (this go only)
**Arkansas: PR #635 (reviewed head 8dd03785): status scraping -> live and legbot_replica true (replica_routing stays false on purpose: Ramon 12-06 removes that flag; BROKER-715).** Effect: Arkansas goes live with its 22 pre-filed 2027 bills; votes and scorecard rules follow when the session opens 2027-01-11 (his 12-05 definition of live).
Steps: (1) the PR is a held draft: Review Tickets marks it ready and merges it through /review-ticket at the head named above or a later reviewed head (the PM asks them now; confirm on GitHub that #635 is MERGED into main before you roll anything out; if it is not merged, stop and report). (2) `rollout-manifest.sh --dry-run` first; read the diff. (3) The real rollout.
**The rollout script takes the WHOLE of main.** So the diff may also contain other PRs that have a go note of the same date (Arkansas #635, Nevada #636, Tennessee #639, Maine #631, Oklahoma #638, Iowa #637) and ddp-open-states main's earlier merges (SD diff_cleaner sd_lines #641, #642 tests, EC2's local SC edit = #634, NY block #543, whichever are on main). Expected: name each line in the diff; any OTHER change to a state manifest line than the ones in the go notes of 12-06 = STOP and report. One rollout may carry several of these gos together; each state's note stands on its own words.
## Ramon's timing words
"we don't need to wait for sunday. a restart doesn't affect scrapers running on fargate": do NOT wait for the Sunday 02:00-04:30 UTC window for this manifest rollout. The script's own safety checks (for example it refuses while a task it must not disturb runs) still decide; if it refuses, report why and stop, do not work around it.
## Gates / checks you keep
The dry run diff read before the real run; validator and drift checks pass (46 valid); a record of what was live before (the manifest md5) for rollback; after the rollout read the live manifest line for Arkansas and report it; no restart of anything else; rollback = re-roll the previous manifest copy.
## NOT approved
Any scrape or re-read (Iowa 2027 scrape, SD re-read, Ohio re-read, Tennessee 115th scrape, Missouri retry); any LegBot hand-start (for example Arkansas' 22 bills); the Nevada go-live PR #521; Maryland #531; South Carolina status; image build or ddp-sync/api-v3 rebuild; the SD Enrolled recompute --commit; deleting rows; Voatz.
Relayed by the PM session from Ramon's pop-up answer. If you only accept a go given in your own session, hold this until Ramon gives it there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
