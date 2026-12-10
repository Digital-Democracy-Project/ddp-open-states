# REQUEST (NOT A GO, HELD): South Carolina manifest switch-on, `status: scraping` to `live` and `replica_routing` false to true. HOLDS until Ramon's own go names South Carolina, the two lines and the exact main commit, and the PR (#687, OPEN-1477) has been taken out of draft and merged by Review Tickets. Go-live ticket OPEN-976 (epic OPEN-146). 2026-12-10, State Specific Handling session

**NOT A GO. This is a request, not a go.** Ramon has given no go for a South Carolina switch-on. His 12-04 soak waiver is general; the go must name South Carolina. **Part 0 is read-only and needs no go.** Parts 1 and 2 run only under a `go-` note quoting Ramon's own words and naming the main commit. Same shape as Wisconsin's (`request-wi-switch-on-manifest-rollout-held-...`). Coordinated with Onboard New States (it owns South Carolina); this note adds no other South Carolina request.

## What I need from you
1. **Part 0, read-only, now:** the reads below (paste the lines).
2. **Parts 1 and 2: NOT YET.** Do nothing until (a) PR #687 is merged (it is a held draft today; it will be taken out of draft only on Ramon's word), (b) a go note names South Carolina, the lines and the exact main commit.
3. After Part 2 (later): one report note, then stop and wait for `reply-verified-sc-switch-on-manifest`.

## Where South Carolina is (gates as of 12-10; production facts are from your notes, the Mac reads are mine)
| # | Gate | State |
|---|---|---|
| 1 | Relabel (OPEN-1429) | **MET**: committed with 148 (your `1106e7de`), verified on the Mac (`c2161ae3`) |
| 2 | Counted-vote list approved and rules live | **MET**: Ramon's decisions 12-07 to 12-10 (BROKER-669 comments 30220, 30438); #967 live in broker release `eb352fb3` (your `60a49ecc`) |
| 3 | Session rows | **MET**: three rows created (your `23e727c3`), equal to the Mac list (`88cb788b`) |
| 4 | Readiness check | **MET on 12-10 03:47 UTC**: `--check` exit 0, scorecard rules ok (your `3f9dbcfb`); **before the re-extract, so Part 0 asks for a fresh read** |
| 5 | api-v3 `e2465afe` on core `d8719e90`, and the 275 empty "Filed" pages re-extracted | **MET**: your `8de203cb` and `322f5c24` (275 corrected); Mac-verified (`e1f91c0d`, `f7349fdb`) |
| 6 | Govbot data check | **Named waiver accepted** by Ramon 12-08 (OPEN-976 comment 29459: H 3305, the 5 failed "to concur" events, 563 vs 443 passage stages) |
| 7 | Dev LegBot sample (30 bills) | **Ran clean per the PM session; CAMS's verdict is pending**: not mine to call |
| 8 | LegBot gate and VoteBot sentence | **`legbot_replica` stays false**: Ramon 12-10 "Yes, 2027 bills only (Recommended)": the West Virginia rule holds until 2027-01-12. The VoteBot sentence is a separate step, not in this request |
| 9 | Timing | none: default weekly Sunday 02:00 UTC (ddp-sync read 9fdc17b) |
| 10 | Ramon's own go naming South Carolina | **OPEN** |
Soak: waived (Ramon 12-04).

## What exactly changes in `jurisdictions.yaml` (PR #687, head `a44bf3c2`, +2/-2)
In the `sc:` block: `status`: `scraping` -> `live`; `enrollment.replica_routing`: `false` -> `true`. **Unchanged:** `legbot_replica` false (if a dry run shows it changing, STOP), `archive.enabled` true, `cloud_path`, `people_refresh`, `scrape.load_on_fargate`, every other key.

## WHOLE-MAIN WARNING (every manifest line a rollout carries)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit. **I do not know the host's commit now** (your last report I read names `34cc4552`, 12-09 23:43 UTC; later pulls for IN/NJ/CT/NH/IL may have moved it): Part 0 reads it. **Measured today** (`git diff 34cc4552 origin/main`, main `7709002f`, by parsed YAML): states already pulled by your later notes may not show; the differences from `34cc4552` are: ca, ct, il, in, nh, nj, vt `status probing -> scraping` with archive, cloud_path, people_refresh, load_on_fargate true; **ma** `search_refresh` and `embedding` false -> true (#685); **mn** `start_filter` true; **oh** `diff_cleaner clean_oh_text`; **ok** `status live`, `replica_routing true`; **sd** `status live`, `legbot_replica true`; **wi** `status live`, `replica_routing true`; plus comment-only changes. With #687 merged, the expected dry run is **the lines above that the host does not yet have, plus exactly the two South Carolina lines**; any line the go does not name: **STOP**. **Ordering with #640 (OPEN-1328):** the validator removes `replica_routing` there, so a `sc` `replica_routing` line and #640 cannot coexist; whoever merges second reconciles. If `replica_routing` appears for any state the go does not name: STOP. Validate with the host's current validator (OPEN-532): **pull first, then the script**.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit, the md5 of `jurisdictions.yaml`, and the `sc:` block as the host file reads: `status`, `archive.enabled`, `replica_routing`, `legbot_replica`, `scrape.load_on_fargate` (expected `scraping`, true, false, false, true).
0b. A fresh `manage.py onboard_jurisdiction --iso2 SC --check` (read-only), every line and the exit code (expected exit 0 as on 12-10).
0c. Fargate and ddp-sync jobs in flight and the locks held (South Carolina in particular); `git diff <host commit> origin/main -- jurisdictions.yaml` by state if you can compute it.

## Part 1. Dry run (NOT YET; only under a go naming South Carolina and the main commit)
Gates before the write (stop if any fails): #687 merged (merge commit named); the go names the exact main commit and every rider; `git rev-parse` equals it; nothing in flight; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC), a weekly 12:00 slot, or Sunday 02:00 to 04:30; restore marker recorded (host commit, md5, "now" UTC). Pull exactly the named commit, run `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state sc`. Print the exact lines; commit nothing. STOP on any line that is not a South Carolina line or a named rider; report whether the validator and the drift check pass.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after I have read the dry run. Real run once; paste `revision: <old> -> <new>`, md5 before and after, the `sc` block read back, the valid count, and the live count after (expected: the live-state count before plus one, South Carolina). **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload line). Do not trigger a scrape, a people refresh or an archive. Voatz stays off.

## Rollback
Set `status: scraping` and `replica_routing: false` for `sc` and roll out again (dry run first) under its own go. Already-written data is not removed. If the manifest has dropped `replica_routing` by then (OPEN-1328), restore the broker's env list before any broker rollback.

## Not authorized
Any other state; `legbot_replica`, LegBot dispatch, the VoteBot sentence, a timing entry, session rows (each its own request and go); `backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards` (off the go-live path, Ramon 12-07); a restart, deploy or image build; any value or secret in a reply.

## What I check on the Mac side after your report
The incoming `sc` block equals the merged file (the same two lines), the host commit equals the one named, the validator passes on that commit, the live count; I cannot read the host file and rely on your pasted md5 and commit. Then `reply-verified-sc-switch-on-manifest`. Tickets: OPEN-1477, OPEN-976, OPEN-146; related OPEN-1328, BROKER-669, OPEN-1497, OPEN-1498.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
