# REQUEST (NOT A GO, HELD): Minnesota switch-on readiness list, what is still missing before switch-on. OPEN-1028 (go-live ticket, epic OPEN-146). 2026-12-10, Onboard New States session

## What I need from you
1. **Nothing to run now except the one report in item 2.** This note is the list of what is missing and the exact steps in order, so you can see the whole path. **NOT A GO.** No Minnesota switch-on is authorized. Everything below that writes holds until a go note quoting Ramon's own words, naming Minnesota, written by the Onboard New States session.
2. **After the Sunday 2026-12-13 02:00 UTC full walk of Minnesota:** one read-only report: is the `mn.ts` watermark published (yes or no, and its time), and did the walk end clean (counts only). This is the only item below that you own before a go exists.
3. **Do not run Parts 1 and 2 (dry run, rollout) until a go note names Minnesota** and the exact main commit.

## Where Minnesota is (status as of 12-10; "Mac" reads are mine, production facts only from your notes)
Manifest block on main (0480c7d7): `status: scraping`, `archive.enabled` true, `people_refresh` true, `cloud_path` true, `scrape.load_on_fargate` true, `scrape.start_filter` true (live on the host per your 12-10 notes); `replica_routing` false, `legbot_replica` false, `search_refresh`, `embedding`, `api_smoke_test`, `qa_sweep`, `broker_bill_event_signal` false. Your readiness re-check (1fa1253d, 12-10): `onboard_jurisdiction --iso2 MN --check` exit 0; four session rows including 2027-2028; migration 0154 applied; outlines 2026 (us_senate 2020).

## The go-live list: each missing item
| # | Missing item | Status | Evidence | Owner |
|---|---|---|---|---|
| 1 | 28-bill LegBot sample (Mac-local, dev) | Run by the PM: 0 ensure-failed. CAMS verdict: **pending** (not posted on the ticket yet) | ticket OPEN-1028, plan comment 30734 | CAMS judges, PM, ONS reads rows |
| 2 | Counted list re-measures at exactly 402 votes on 261 bills, and the 20-bill check against revisor.mn.gov | **NOT DONE** (Ramon said yes to the check 12-10; approval 12-08 holds only if it re-measures at exactly 402/261) | comments 29016, 30740 | ONS |
| 3 | The 26 latest-action lines, quick read | Done on the Mac side 12-10 (see below); no live-site reads this run | this note | ONS |
| 4 | Govbot 329 warnings | **ACCEPTED** as a named exception by Ramon 12-10 (267 more votes in our copy, 36 title wording, 26 latest-action) | comment 30740 | done |
| 5 | Readiness check, session rows, scorecard rules, outlines | **DONE** | your reply 1fa1253d | done (prod) |
| 6 | `mn.ts` watermark published after the Sunday walk | **NOT VERIFIED**, expected after 12-13 02:00 UTC | request item 2 above | prod |
| 7 | LegBot gate and VoteBot sentence (checklist line 17) | OPEN. Open question: the 2027-only rule (West Virginia, South Carolina) would keep `legbot_replica` false for Minnesota until 2027-01-12 | PR below | Ramon (decision), PM (lists) |
| 8 | Voatz organization | **Not needed.** Scorecards show not-applicable at launch for a state without a Voatz organization (Ramon 12-10) | ticket | n/a |
| 9 | Soak | **Not applicable** (standing rule 12-04: green is the data-quality gates plus the ability to scrape) | ticket | n/a |
| 10 | Ramon's own go naming Minnesota | **OPEN. Ramon said "not yet" on 12-10.** | comment 30740 | Ramon |

## The 26 latest-action lines (read-only, Mac replica against the govbot snapshot; no live-site requests)
Re-ran the coverage check on the Mac replica: 329 warnings, 0 failures, 26 of them latest-action, all Senate files. 23 differ only in which line is called latest: ours "Secretary of State, Filed <date>", govbot "Secretary of State chapter N <date>" (22) or "effective date <date>" (1); **the date is identical in all 23**. The other 3 (SF 2300, SF 3236, SF 4504) are the same calendar day: our last stored line is the House "Senate file first reading, referred to ..." entry after "Received from Senate"; govbot's is the earlier Senate line of that day (I confirmed all three on the replica). Result: our stored last line is the last line of each bill's history; nothing missing. Six of the 26 were already read on the legislature's site on 12-09 (ticket comment 30002); the other 20 are unread there, matched by text pattern only.

## The switch-on steps in order (all NOT YET; each under a go)
1. **The manifest PR.** Draft pull request #706 (head d2adae57, held, never merged by its author): two keys in the `mn:` block, `status` scraping to `live` and `enrollment.replica_routing` false to true, +2/-2. `legbot_replica` stays false unless Ramon decides otherwise. Review Tickets merges it only after Ramon's go.
2. **Part 0, read-only (can be answered with item 2 above):** the host's ddp-open-states commit, the md5 of `jurisdictions.yaml`, the `mn:` block as the host file reads it, jobs in flight, and `git diff <host commit> origin/main -- jurisdictions.yaml` by state (the rollout carries all of main: any other merged line is a rider, STOP on any line the go does not name).
3. **Part 1, dry run** (only under a go naming Minnesota and the main commit): pull exactly that commit, `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state mn`; print the exact lines; commit nothing; STOP if any line is not a Minnesota line or a named rider. Gates before: nothing in flight, no ddp-sync job in the last 10 to 12 minutes, not Sunday 02:00 to 04:30 UTC, not within 20 minutes of a nightly start; record the host commit, md5 and "now".
4. **Part 2, the rollout** (only after I have read the dry run): the real run once; paste old to new revision, md5 before and after, the `mn` block read back. Do not restart ddp-sync or api-v3; do not trigger a scrape, people refresh or archive.
5. **LegBot dispatch list:** `legbot_replica` true and the dispatch list: its own request and go; the 2027-only decision comes first.
6. **VoteBot state list** and **the broker's state list** (the broker derives "switched on" from the manifest status): each its own request and go, if the plan needs them after the manifest step.
7. `status: live` is item 1 of this list; no soak.

## Rollback
Set `status: scraping` and `replica_routing: false` for `mn` and roll out again (dry run first), under its own go. Stored data is not removed.

## Not authorized
Any other state; a scrape, people refresh, archive, restart, deploy or image build; session rows, timing entries, `legbot_replica`, LegBot dispatch, VoteBot or broker list changes (each its own request and go); `backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards` (off the go-live path, Ramon 12-07); any value or secret in a reply.

## What I check on the Mac side after your report
`mn.ts` result against the Sunday walk's counts (bills, vote events, documents unchanged or growing as expected); after any later rollout: the incoming `mn` block equals the merged PR (same two lines), the host commit equals the one named, the validator passes on that commit, then `reply-verified-mn-switch-on-manifest`. I cannot read the host file; I rely on your pasted commit and md5.

Written by the Onboard New States session. Tickets: OPEN-1028, OPEN-146, OPEN-1181, OPEN-1099.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
