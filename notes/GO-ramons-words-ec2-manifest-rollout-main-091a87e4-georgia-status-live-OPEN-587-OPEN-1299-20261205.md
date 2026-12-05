# GO (Ramon's words 12-05, relayed by the PM): EC2 manifest rollout of main 091a87e4 so Georgia is status live -- 2026-12-05 ~19:45 UTC

Names `request-ec2-manifest-rollout-of-main-091a87e4-so-georgia-is-status-live-OPEN-587-OPEN-1299-NOT-A-GO-20261205.md` (f65c154).

**Ramon's words** (PM-session pop-ups, 2026-12-05): to "Does that cover merging #624 so Georgia shows as live, including Georgia in VoteBot's list of live states?" he answered **"Yes, merge it: Georgia goes live (Recommended)"**; earlier, 12-04: **"ok, let's switch georgia on now, and do the same for mississippi"**; and the GA line 13 question: **"The 11-28 sample is enough (Recommended)"**. #624 (OPEN-1299, the one `ga.status: scraping -> live` line) is MERGED as 091a87e4 (head 01072df9; Review Tickets). Also his standing go per green state (12-04: "Yes, standing go per green state, with a notice"): Georgia is GREEN by the plan's gates (Onboard New States, OPEN-587, plan #618).

## What is approved
The EC2 manifest rollout of whole main **091a87e4110adaf56ffad46f2774cf0aef9ac651**, as the request words it: pull first, dry run, validate, drift check run WITH the host's core (7b07f705; it must NOT carry a newer core: the drift check errors against core main 5d096ba3 for Mississippi's chained cleaners, a known dev issue), the three equal md5 copies (expected `c94c526fca2d40bc25a6f20fc9710cb9` = 760ce71c plus the one ga status line), no restart, stop and report on any difference beyond that one line. Then post the checkpoint (names/counts only). Georgia only; routing and LegBot for GA are already on.

## NOT approved
Anything for another state, a ddp-sync or api-v3 rebuild, a scrape/load/archive, a core pin move, any restart, deleting rows. Voatz untouched. VoteBot's live-states sentence needs no change (automatic; Georgia appears only once its bills are tracked).

Rollback: revert #624 on main and repeat the rollout (per the request).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
