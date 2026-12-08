# REQUEST (NOT A GO, HELD for the merge of #678 and Ramon's own go): West Virginia manifest switch-on, `status: scraping` to `live` and `replica_routing` false to true. OPEN-1427 (go-live ticket OPEN-990, epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming West Virginia, the lines it carries (the riders by name) and the exact main commit. Ramon has given no go for any West Virginia switch-on. **Part 0 is read-only and needs no go. The dry run (Part 1) and the rollout (Part 2) run only under a go note quoting Ramon.**

## What I need from you
1. **Part 0, read-only, now:** the three reads below (paste the lines).
2. **Part 1 (dry run) and Part 2 (the rollout): NOT YET.** Do nothing until (a) ddp-open-states #678 is merged by Review Tickets or Ramon and (b) a go note names West Virginia, the riders and the exact main commit (it can only name a commit that includes #678's merge). I will post a one-line update note when #678 is merged.
3. **No ddp-sync change, restart or PR is part of this note.**
4. After Part 2 (later): one report note, then stop and wait for `reply-verified-wv-manifest-rollout`.

## Why (plain words)
West Virginia's full 2026 read is loaded and checked, and Ramon approved the counted-vote list (851/843, OPEN-990 comment 29443, OPEN-1398 comment 29442). Switching it on means the manifest says `status: live` and `replica_routing: true`. `legbot_replica` stays false (LegBot for West Virginia waits for the 2027 session). The held draft is ddp-open-states **#678** (DRAFT, head `b2082b9b4cebeab220c333525f857ed8bf0164ff`, branch `feat/OPEN-1427-wv-switch-on`).

## What exactly changes in `jurisdictions.yaml` (#678's diff, +2/-2)
Two lines inside the `wv:` block, nothing else:
* `status`: `scraping` -> `live`
* `enrollment.replica_routing`: `false` -> `true`

Unchanged by it: **`legbot_replica` false** (if the dry run shows it changing, STOP), `archive.enabled` true (already), `cloud_path`, `people_refresh`, every other key and every other state. No `timing.wv` entry is part of this (ddp-sync config is not authorized here).

## Gates the go must record (as of 12-08)
1. **Ramon's go naming West Virginia: OPEN** (his 12-04 soak waiver is general; the go names the state).
2. **Counted list: MET.** Ramon approved the new 851/843 list on 12-08.
3. **Migration 0155 LIVE and the scorecard rules line OK on a prod note: MET.** Your report 4463ceb (migration 0155 live) and your reply 0c654ef9 (12-08 18:26 UTC): `[ok] scorecard rules: judged by its vote events`.
4. **Soak: waived** (Ramon 12-04 standing rule).

## WHOLE-MAIN WARNING (every manifest line a rollout carries)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit, not one PR. Computed 12-08 in a scratch clone:
* **Host's manifest commit as the newest read names it:** `783cc6c06915b1b16679f0cfe07caf9b031ddf30` (md5 of the host file `55013915fe82f793bfc703eb92677952`; your Part 0 reply `reply-read-only-batch-wv-ms-in-tn-part-0s-20261208`). If the host has moved, the list is shorter.
* **ddp-open-states `main` today = `a4819b5`.** `git diff 783cc6c0 a4819b5 -- jurisdictions.yaml` is **11 added lines, two states, nothing else**:
  1. **Florida `fl`, #664 (OPEN-1405), 4 lines:** `quality.accepted_unmatched_voters` with three names (Robinson, Alvarez, Holley).
  2. **Illinois `il`, #676 (OPEN-1421), 7 lines:** `votes.named_votes_source: legiscan` plus a 6-line comment block in the file header. It needs a LegiScan key on the collection task (a production step, not part of this note).
* **Ramon's decision (12-08, relayed by the PM): "Name them in the go (Recommended)"; no cherry-pick PR.** So the go must name these riders (FL 4 lines, IL 7 lines) and the main commit.
* **Expected dry run (12-08): the two West Virginia lines plus the 11 rider lines (13 changed lines) and nothing else.** Recompute it against the host's commit at go time: if main moved or the host moved, the list differs. **ANY other line: STOP and report.**
* **Held PRs that would ride along if merged first (all drafts):** #640 (remove `enrollment.replica_routing`; see Ordering), #672 New Jersey, #675 Connecticut, #674 California, #666 Indiana, #663 New Hampshire, #652 (`load_on_fargate` true for every scraping and live state, which changes the `wv` block too), #615 Vermont, #607 Minnesota, #606 Kansas. If any is merged before the go, its lines are in the go or you stop.
* The script validates the incoming file with the incoming validator. Say if the validator or the drift check fails.

## Ordering with #640 (OPEN-1328) and BROKER-715
BROKER-715's order is: (1) the broker release, (2) OPEN-1328 (#640, removes `replica_routing`), (3) the manifest rollout last. Step 1 is done: your checkpoint e155462a shows broker `efee31c0` (BROKER-715's code, #939) LIVE 12-06 19:23 to 19:27 UTC; its Stage 0 list already had WV as switched on by status. #640 adds `replica_routing` to the validator's removed fields, so a `wv` `replica_routing` line cannot coexist with it. #640 is out of date against main by itself (conflicting) and will conflict on the `wv` block once #678 merges. **Whoever merges second reconciles:** if #640 is merged first, #678 keeps only `status: live` (then the go names one WV line, not two). **If `replica_routing` appears as a line in the dry run diff for any state and the go does not name it, STOP.** Rollback caveat from BROKER-715: once the manifest has dropped `replica_routing`, restore the broker's env list before any broker rollback.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5 (expected `783cc6c0`, `55013915fe82f793bfc703eb92677952`), and the `wv:` block as the host file reads: `status`, `archive.enabled`, `replica_routing`, `legbot_replica` (expected `scraping`, true, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held (West Virginia in particular).
0c. If you can compute it from the host's clone after `git fetch`: `git diff <host commit> origin/main -- jurisdictions.yaml` summarized by state (state, key, old -> new): the lines a rollout would change today.

## Part 1. Dry run (NOT YET; only under a go naming West Virginia and the main commit)
**Gates before the write (stop if any fails):** #678 merged (name its merge commit); the go names the exact main commit and it includes #678; the code is what the go says (`git rev-parse`); **nothing in flight; no ddp-sync job in the last 10 to 12 minutes**; not within 10 minutes of Sunday 02:00 UTC or a nightly start; restore marker recorded (the host's manifest commit, file md5, and "now").
1. Pull exactly the named commit and run `rollout-manifest.sh --dry-run`. **Print the exact lines; do not commit anything.** Paste the `jurisdictions.yaml` diff against the host's commit.
2. **STOP and report if any line is not the West Virginia lines or a named rider.** Report whether the validator and the drift check pass.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after Part 1's dry run is read by me and the go names West Virginia, its lines, the riders and the main commit.
1. Real run once. Paste `revision: <old> -> <new>`, md5 before and after, the `wv` block read back, the manifest valid count.
2. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job, one log line).
3. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-wv-manifest-rollout`.

## Rollback
Set `status: scraping` and `replica_routing: false` for `wv` and roll the manifest out again, **dry run first**, by a new request with its own go. Already-written data is not removed. Triggers: replica read failures on the routed path or unexpected errors for West Virginia.

## Not authorized
Any other state (no line may ride along unless the go names it: stop on one); `all`; `legbot_replica`; session rows; a scrape, an archive, a people refresh or a people load; a ddp-sync `timing.wv` entry or any ddp-sync config change, PR, deploy or restart; any restart of any service; the broker or its state list; any image build; any recompute.

## What I check on the Mac side after your report
`git diff <host commit> <the named commit> -- jurisdictions.yaml` against your read-back; the `wv` block says `status: live` and `replica_routing: true` with `legbot_replica` false; every other state's block unchanged except the named riders; the broker's WV readiness line healthy; the Mac api-v3 `/ddp/enrollment` routing shows West Virginia; the broker coverage list shows WV `live`.

Tickets: OPEN-1427, OPEN-990, OPEN-146, OPEN-1398. Related: OPEN-1328 / BROKER-715 (#640), BROKER-661.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
