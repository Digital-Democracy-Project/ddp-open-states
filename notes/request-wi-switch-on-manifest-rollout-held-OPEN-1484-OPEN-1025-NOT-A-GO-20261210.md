# REQUEST (NOT A GO, HELD): Wisconsin manifest switch-on, `status: scraping` to `live` and `replica_routing` false to true. HOLDS until the PR (OPEN-1484) is merged by Review Tickets, the gates below are met on prod notes, and Ramon's own go names Wisconsin, the lines and the main commit. OPEN-1484, go-live ticket OPEN-1025 (epic OPEN-146). 2026-12-10, Votebot Upgrades session (for Onboard New States)

**NOT A GO. This is a request, not a go.** Ramon has given no go for any Wisconsin switch-on. His 12-04 soak waiver is general; the go must name Wisconsin. **Part 0 is read-only and needs no go.** Part 1 (dry run) and Part 2 (the rollout) run only under a `go-` note quoting Ramon's own words and naming the main commit. Same shape as Vermont's (`request-vt-manifest-rollout-615-...`) and Delaware's (`request-de-manifest-rollout-switch-on-held-...`) requests.

## What I need from you
1. **Part 0, read-only, now:** the reads below (paste the lines).
2. **Part 1 and Part 2: NOT YET.** Do nothing until (a) the Wisconsin switch-on PR is merged (its number is named in a one-line update note when OPEN-1484's builder has it up; it is a held draft today), (b) the gates below show met on notes from you, and (c) a go note names Wisconsin, the lines and the exact main commit.
3. After Part 2 (later): one report note, then stop and wait for `reply-verified-wi-switch-on-manifest`.

## Where Wisconsin is (the gates, as of 12-10; the Mac reads are mine, the production ones are yours)
| # | Gate | State |
|---|---|---|
| 1 | Core pin carries OPEN-1450 and the not-a-version papers are flagged | **MET**: pin `fcb67055` live (your 3c483a6e); recompute committed 12-09 21:30 UTC (a3d35196), verified on the Mac (323cea99) |
| 2 | First scrape loaded and checked | **MET**: 2,749 + 2 bills, 356 people, structural gates 5/5 on the live pin |
| 3 | Scorecard rules (migration 0160) live, and the readiness line OK | **Live** (your 60a49ecc: `WI vote_event own config`; configs 42); **the readiness line itself is not re-read yet** (request in the broker notes) |
| 4 | Counted-vote list approved by Ramon | **MET** ("Approve the list", PM session record, BROKER-694 comment 30179) |
| 5 | Wisconsin session rows in the broker | **OPEN** (broker request 22819c54: read-only reads and a dry run; the create is a later request under its own go) |
| 6 | Timing entry | **OPEN** (ddp-sync request 332597a, #371) |
| 7 | Rescrape on image v161 (15 resolution roll calls labelled passage, 3 passage actions tagged) | **OPEN** (ddp-sync request 332597a) |
| 8 | Govbot data check: the sponsorship-count waiver (Tier 2, our copy higher by about 9) | **OPEN, Ramon's call** |
| 9 | LegBot gate and VoteBot sentence | **OPEN**; `legbot_replica` stays false in this PR (the West Virginia rule, "only 2027 LegBot summaries"); whether it holds for Wisconsin is Ramon's question, in the PR body |
| 10 | Ramon's own go naming Wisconsin | **OPEN** |
Soak: waived (Ramon 12-04).

## What exactly changes in `jurisdictions.yaml` (the PR, when it exists)
Two lines in the `wi:` block, +2/-2, nothing else: `status`: `scraping` -> `live`; `enrollment.replica_routing`: `false` -> `true`. **Unchanged:** `legbot_replica` false (if the dry run shows it changing, STOP), `archive.enabled` true, `cloud_path`, `people_refresh`, `scrape.load_on_fargate` true (already on the host), every other key. No `timing.wi` entry is part of this note (ddp-sync config is a separate request).

## WHOLE-MAIN WARNING (every manifest line a rollout carries)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit. **Host commit as your newest read names it: `6d63a892` (CA report, 12-10 01:45 UTC).** On the Mac, `git diff 6d63a892 origin/main -- jurisdictions.yaml` is **empty** today (main `f0acea13`), so with the Wisconsin PR merged the expected dry run is **exactly the two Wisconsin lines (2 added / 2 removed)** plus any other held draft that was merged first (open drafts that would ride along if merged first: #640 removes `replica_routing`, #684 Oklahoma, #687 South Carolina, #688 South Dakota, #690 D.C., #691 New York, #685 Massachusetts, #663/#666/#672/#675 other states). Any other line the go does not name: **STOP**. **Ordering with #640 (OPEN-1328):** it adds `replica_routing` to the validator's removed fields, so a Wisconsin `replica_routing` line cannot coexist with it; whoever merges second reconciles (if #640 is merged first, the Wisconsin PR keeps only `status: live`). If `replica_routing` appears in the dry run for any state and the go does not name it, STOP.
Validate with the host's current validator (OPEN-532): **pull first, then the script** (Ramon, 2026-11-10).

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and the md5 of `jurisdictions.yaml`, and the `wi:` block as the host file reads: `status`, `archive.enabled`, `replica_routing`, `legbot_replica`, `scrape.load_on_fargate` (expected `scraping`, true, false, false, true).
0b. Fargate and ddp-sync jobs in flight now, and the locks held (Wisconsin in particular).
0c. If you can compute it from the host's clone after `git fetch`: `git diff <host commit> origin/main -- jurisdictions.yaml` by state (state, key, old -> new).

## Part 1. Dry run (NOT YET; only under a go naming Wisconsin and the main commit)
Gates before the write (stop if any fails): the PR merged (merge commit named); the go names the exact main commit; `git rev-parse` equals it; nothing in flight; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC), a weekly 12:00 slot, or Sunday 02:00 to 04:30; restore marker recorded (host commit, md5, "now" UTC). 1. Pull exactly the named commit, run `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state wi`. **Print the exact lines; commit nothing.** 2. STOP on any line that is not a Wisconsin line or a named rider; report whether the validator and the drift check pass.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after I have read the dry run. Real run once; paste `revision: <old> -> <new>`, md5 before and after, the `wi` block read back, the valid count. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload line). Do not trigger a scrape, a people refresh or an archive.

## Rollback
Set `status: scraping` and `replica_routing: false` for `wi` and roll out again (dry run first) under its own go. Already-written data is not removed. If the manifest has dropped `replica_routing` by then (OPEN-1328), restore the broker's env list before any broker rollback.

## Not authorized
Any other state; the rescrape, session rows, timing entry, LegBot dispatch or `legbot_replica` (each its own request and go); `backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards` (off the go-live path, Ramon 12-07); a restart, deploy or image build; any value or secret in a reply.

## What I check on the Mac side after your report
The incoming `wi` block equals the PR's merged file (same two lines), the host commit equals the one named, the validator passes on that commit. I cannot read the host file; I rely on your pasted md5 and commit. Then `reply-verified-wi-switch-on-manifest`. Tickets: OPEN-1484, OPEN-1025, OPEN-146; related SYNC-252, BROKER-694, OPEN-1462, OPEN-1471, OPEN-1328.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
