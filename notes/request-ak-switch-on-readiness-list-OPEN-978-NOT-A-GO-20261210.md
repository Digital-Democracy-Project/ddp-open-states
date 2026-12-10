# REQUEST (NOT A GO, HELD): Alaska switch-on readiness list, what is still missing before switch-on. OPEN-978 (go-live ticket, epic OPEN-146). 2026-12-10, Onboard New States session

## What I need from you
1. **Nothing to run now except the one read-only report in item 2.** This note is the list of what is missing and the exact steps in order, so you can see the whole path. **NOT A GO.** No Alaska switch-on is authorized. Everything below that writes holds until a go note quoting Ramon's own words, naming Alaska, written by the Onboard New States session.
2. **One read-only report (no go needed):** the host's values for `ak` in the manifest it reads (`status`, `replica_routing`, `legbot_replica`, `scrape.start_filter`, `archive.enabled`), the host's ddp-open-states commit and the md5 of `jurisdictions.yaml`, and the live scrapers image tag and task-definition revision. One line each.
3. **Do not run any dry run or rollout for Alaska until a go note names Alaska and the exact main commit.**

## Where Alaska is (status as of 12-10; "Mac" reads are mine, production facts only from your notes)
Manifest block on main (f342aa86): `status: scraping`, `archive.enabled` true, `people_refresh` true, `cloud_path` true, `scrape.load_on_fargate` true, `scrape.start_filter` true, `votes_scraper` false (correct: Alaska has no separate votes scraper; the bills scraper reads votes from the journal pages); `replica_routing` false, `legbot_replica` false, `search_refresh`, `embedding`, `api_smoke_test`, `qa_sweep`, `broker_bill_event_signal` false. Rolled out to the host 12-03 (your report on main f410359c).
Data (Mac replica, 12-10, session 34 only): 857 bills, 1,529 versions (all archived), 1,077 vote events, 34,340 person votes (0 unresolved), 2,741 sponsorships, 171 people. First scrape 12-06; whole-session re-read 12-07 (SSCR 1 repaired, your report d728319, verified on the Mac 1e4ff42).
Your readiness check (reply 1097b84a, 12-10): `onboard_jurisdiction --iso2 AK --check` exit 0; session rows 33, 34 and 35 (the 35th Legislature, 2027-01-19 to 2029-01-15, 0 bills); scorecard rules ok; outlines AK/2026 (cd, sldl, sldu).

## The rebuild "on core a2714461": what it was, whether it ran, what it changes
It was a rebuild of ddp-sync and api-v3 (the code, not the data) so the website shows Alaska's new version order (OPEN-1333). Ramon's go was 12-06 (note 4c5d79b, "Yes, rebuild both now (Recommended)"). The 673 corrected bills were saved earlier by the recompute (your report, 12-06 04:54 UTC, 673 documents). **Status: it ran, folded into a newer rebuild.** Your checkpoint of 12-06 23:15 UTC says the rebuild at core 6067154 "also covers the never-run a2714461 rebuild"; HB 285's versions read in the new order from api-v3; drift gate exit 0. The consumers were rebuilt again on 12-09 at core fcb67055 (your report, drift gate exit 0). Both a2714461 and 6067154 are ancestors of fcb67055 (checked with git on the Mac). **It does not change the 28-bill sample inputs or the quality-check numbers:** all my 12-10 measures (Stage 3, govbot check, bill stages, 1,077 events and 552 labelled passage) were taken after it, on fcb67055. **ONS re-measures nothing for this rebuild.** The next re-measure is only after a later core pin or a rescrape.

## The go-live list: each missing item
| # | Missing item | Status | Evidence | Owner |
|---|---|---|---|---|
| 1 | 28-bill LegBot sample (Mac-local, dev; 28 bills, 75 hops, 6 Claude changelogs; HB 110 and HB 263 left out) | **NOT RUN.** Plan ready; queued after Wisconsin's; CAMS judges, ONS reads rows | ticket OPEN-978 comment 30739 | PM runs, CAMS judges, ONS reads rows |
| 2 | OPEN-1342 advisory wordings judged once with the sample: SB 174 "FAILED TO ADOPT FIN HCS", HB 193 "RESCIND ACTION (ADOPTING) AM 1 FAILED" | **NOT JUDGED** | comments 30372, 30739 | ONS (judges with item 1), Ramon only if it goes two ways |
| 3 | Stage 3 gates | **DONE**, 4 of 5 pass, 0 warnings, 0 failures; the 5th (unique vote keys) NOT RUN: 0 of 1,077 votes carry a dedupe_key. Not a blocker by the Nevada and Maine precedent unless Ramon wants a scraper ticket | ticket line 6 | done (ONS) |
| 4 | Govbot data check | **DONE**, 4,424 of 4,507 pass, 82 warnings, 0 failures (70 latest-action wording or order, 7 vote-tally pairings, 1 title, 1 sponsorship count, 1 local-only bill, plus the advisory). Ramon's acceptance as a named exception: **NOT YET ASKED** | ticket line 7 | Ramon (accept) |
| 5 | Bill stages read by eye | MEASURED, **not judged by eye**: 857 bills, passed-both-without-passed-one 1, Passed one chamber 237, no mapped action 17 | ticket line 8 | ONS |
| 6 | Readiness check, session rows, scorecard rules, outlines | **DONE** | your reply 1097b84a | done (prod) |
| 7 | Counted list (432 of 1,077 events on 240 bills, approved 12-07) re-measured in the broker | **WAITS** on the first poll-tracked Alaska bill (Ramon 12-07); not a go-live gate | ticket line 15b-i, BROKER-670 comment 28487 | later (ONS, prod) |
| 8 | Voatz organization | **Not needed at launch.** Alaska has none (BROKER-233); scorecards show not-applicable (Ramon 12-10) | ticket | n/a |
| 9 | Soak | **Not applicable** (standing rule 12-04: green is the data-quality gates plus the ability to scrape) | ticket | n/a |
| 10 | The 4 "(fld H/S)" papers with no stage and versions with no version date (order by letter) | Known, not judged; the sample covers one (HCR 7) | ticket lines 11/12 | ONS |
| 11 | LegBot gate and VoteBot sentence (checklist line 17) | OPEN. `legbot_replica` timing is Ramon's call (see step 5) | below | Ramon (decision), PM (lists) |
| 12 | Ramon's own go naming Alaska | **OPEN. Not given.** | ticket | Ramon |

## The switch-on steps in order (all NOT YET; each under a go)
1. **The manifest PR** (none opened; the PM decides): two keys in the `ak:` block, `status` scraping to `live` and `enrollment.replica_routing` false to true, +2/-2, same shape as Minnesota's. `legbot_replica` stays false for now. Review Tickets merges it only after Ramon's go.
2. **Part 0, read-only** (the report in item 2 above, plus): `git diff <host commit> origin/main -- jurisdictions.yaml` by state (the rollout carries all of main: any other merged line is a rider; STOP on any line the go does not name), jobs in flight.
3. **Part 1, dry run** (only under a go naming Alaska and the main commit): pull exactly that commit, `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state ak`; print the exact lines; commit nothing; STOP if any line is not an Alaska line or a named rider. Gates before: nothing in flight, no ddp-sync job in the last 10 to 12 minutes, not Sunday 02:00 to 04:30 UTC, not within 20 minutes of a nightly start; record the host commit, md5 and "now".
4. **Part 2, the rollout** (only after I have read the dry run): the real run once; paste old to new revision, md5 before and after, the `ak` block read back. Do not restart ddp-sync or api-v3; do not trigger a scrape, people refresh or archive.
5. **LegBot flag and dispatch list: `legbot_replica` stays false until the 35th Legislature opens (2027-01-19).** What the evidence supports: LegBot summarises 2027 bills only (Ramon 12-08, "yes, but i still only want 2027 legbot summaries"); the post-archive hook hands LegBot only sessions starting in 2027 or later (SYNC-243, in the running code per your 12-10 reply), so even a true flag would not summarise 2025-2026 bills; Alaska's first scheduled scrape after the opening is Sunday 2027-01-24 02:00 UTC (the dynamic cadence might run sooner, not verified). Same shape as the held West Virginia and Delaware proposal. **Ramon's call:** flip with the switch-on, or hold the flip to its own manifest rollout about 2027-01-20 to 2027-01-22 (my recommendation: hold, as for WV and DE). Either way its own request and go.
6. **VoteBot state list** and **the broker's state list** (the broker derives "switched on" from the manifest status): each its own request and go, only if the plan needs them after step 4.
7. `status: live` is step 1; no soak.

## Rollback
Set `status: scraping` and `replica_routing: false` for `ak` and roll out again (dry run first), under its own go. Stored data is not removed.

## Not authorized
Any other state; a scrape, people refresh, archive, restart, deploy or image build; session rows, timing entries, `legbot_replica`, LegBot dispatch, VoteBot or broker list changes (each its own request and go); `backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards` (off the go-live path, Ramon 12-07); any value or secret in a reply.

## What I check on the Mac side after your report
Your item 2 values against main's `ak` block; after any later rollout: the incoming `ak` block equals the merged PR (same two lines), the host commit equals the one named, the validator passes on that commit, then `reply-verified-ak-switch-on-manifest`. After the 28-bill sample: the rows on the dev broker against the stored text changes, the verdict on the ticket. I cannot read the host file; I rely on your pasted commit and md5.

Written by the Onboard New States session. Tickets: OPEN-978, OPEN-146, OPEN-1333, OPEN-1342, BROKER-670.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
