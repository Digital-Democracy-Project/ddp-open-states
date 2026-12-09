# REQUEST (NOT A GO, HELD for the merge of #680 and Ramon's own go): Delaware manifest switch-on, `status: scraping` to `live` and `replica_routing` false to true. OPEN-1449 (go-live ticket OPEN-1023, epic OPEN-146). 2026-12-09, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Delaware, the lines it carries (the riders by name) and the exact main commit. Ramon has given no go for any Delaware switch-on. **Part 0 is read-only and needs no go. The dry run (Part 1) and the rollout (Part 2) run only under a go note quoting Ramon.**

## What I need from you
1. **Part 0, read-only, now:** the three reads below (paste the lines).
2. **Part 1 (dry run) and Part 2 (the rollout): NOT YET.** Do nothing until (a) ddp-open-states #652, then #679, then #680 are merged by Review Tickets or Ramon, in that order, and (b) a go note names Delaware, every rider and the exact main commit (it can only name a commit that includes #680's merge). I will post a one-line update note when they are merged.
3. **No ddp-sync change, restart or PR is part of this note.**
4. After Part 2 (later): one report note, then stop and wait for `reply-verified-de-manifest-rollout`.

## Why (plain words)
Delaware's data is loaded and checked, Ramon approved the counted-vote list on 12-08, and he waived the soak on 12-04. Switching it on means the manifest says `status: live` and `replica_routing: true`. `legbot_replica` stays false (LegBot waits for the 2027 session). The held draft is ddp-open-states **#680** (DRAFT, head `c33ef3a7ece19d4f98fe9f6bb2b30038ff1e577d`, branch `feat/OPEN-1449-de-switch-on`). The Delaware 22-bill text refresh (OPEN-1408, your go ccc58f5) is NOT a gate for this.

## What exactly changes in `jurisdictions.yaml` (#680's diff, +2/-2)
Two lines inside the `de:` block, nothing else:
* `status`: `scraping` -> `live`
* `enrollment.replica_routing`: `false` -> `true`

Unchanged by it: **`legbot_replica` false** (if the dry run shows it changing, STOP), `archive.enabled` true (already), `cloud_path`, `people_refresh`, every other key. No `timing.de` entry is part of this (ddp-sync config is not authorized here; with no entry the schedule default applies: weekly Sunday 02:00 UTC, dynamic cadence may raise it; ddp-sync timing #353 / SYNC-231 is held).

**`scrape.load_on_fargate` for `de` is false on main today and #680 does not touch it.** Held #652 (OPEN-1250) sets it true for `de` (and every scraping/live state), and #679 (OPEN-1441) makes the validator refuse `scraping`/`live` with it false. Merge order is #652, #679, #680, so the dry run of a go that includes them shows `de.scrape.load_on_fargate: false -> true` as a named line of #652. A trial merge of #680 with #652 and #679 passes the validator and the drift check (and the checker refuses `de` live with the flag false, so the order matters).

## Gates the go must record (as of 12-09)
1. **Ramon's go naming Delaware: OPEN** (his 12-04 soak waiver is general; the go names the state).
2. **Scorecard rules (migration 0153) LIVE and the line OK on a prod note: MET.** Your report 4463ceb and your reply 0c654ef9 (12-08 18:26 UTC): `[ok] scorecard rules`.
3. **Counted-vote list: MET** (approved 12-08).
4. **Soak: waived** (Ramon 12-04).

## WHOLE-MAIN WARNING (every manifest line a rollout carries)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit, not one PR. Computed 12-09 in a scratch clone:
* **Host's manifest commit as the newest read names it:** `783cc6c06915b1b16679f0cfe07caf9b031ddf30`. If the host has moved, the list is shorter.
* **ddp-open-states `main` today = `a4819b5`.** `git diff 783cc6c0 a4819b5 -- jurisdictions.yaml` is **11 added lines, two states, nothing else**:
  1. **Florida `fl`, #664 (OPEN-1405), 4 lines:** `quality.accepted_unmatched_voters` with three names (Robinson, Alvarez, Holley).
  2. **Illinois `il`, #676 (OPEN-1421), 7 lines:** `votes.named_votes_source: legiscan` plus a 6-line comment block in the file header. It needs a LegiScan key on the collection task (a production step, not part of this note).
* **Expected dry run today: the two Delaware lines plus the 11 rider lines (13 changed lines) and nothing else.** With #652 and #679 merged first, add their lines (all scraping/live states' `load_on_fargate`, a comment block and the validator rule) and name each in the go.
* **Held drafts that would ride along if merged first:** #652, #679, #640 (remove `enrollment.replica_routing`; see Ordering), #666 Indiana, #672 New Jersey, #675 Connecticut, #674 California, #678 West Virginia. If any is merged before the go, its lines are in the go or you stop.
* The script validates the incoming file with the incoming validator. Say if the validator or the drift check fails.

## Ordering with #640 (OPEN-1328) and BROKER-715
BROKER-715's order is: (1) the broker release, (2) OPEN-1328 (#640, removes `replica_routing`), (3) the manifest rollout last. Step 1 is done: your checkpoint e155462a shows broker `efee31c0` LIVE 12-06. #640 adds `replica_routing` to the validator's removed fields, so a `de` `replica_routing` line cannot coexist with it; #640 conflicts with main and will conflict on the `de` block once #680 merges. Whoever merges second reconciles: if #640 is merged first, #680 keeps only `status: live`. **If `replica_routing` appears as a line in the dry run for any state and the go does not name it, STOP.** Rollback caveat: once the manifest has dropped `replica_routing`, restore the broker's env list before any broker rollback.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5, and the `de:` block as the host file reads: `status`, `archive.enabled`, `replica_routing`, `legbot_replica`, `scrape.load_on_fargate` (expected `scraping`, true, false, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held (Delaware in particular; its first full walk is long).
0c. If you can compute it from the host's clone after `git fetch`: `git diff <host commit> origin/main -- jurisdictions.yaml` summarized by state (state, key, old -> new).

## Part 1. Dry run (NOT YET; only under a go naming Delaware and the main commit)
**Gates before the write (stop if any fails):** #652, #679 and #680 merged (name the merge commits); the go names the exact main commit and it includes them; the code is what the go says (`git rev-parse`); **nothing in flight; no ddp-sync job in the last 10 to 12 minutes**; not within 10 minutes of Sunday 02:00 UTC or a nightly start; restore marker recorded (host manifest commit, file md5, "now").
1. Pull exactly the named commit and run `rollout-manifest.sh --dry-run`. **Print the exact lines; do not commit anything.** Paste the `jurisdictions.yaml` diff against the host's commit.
2. **STOP and report if any line is not a Delaware line or a named rider.** Report whether the validator and the drift check pass.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after Part 1's dry run is read by me and the go names Delaware, its lines, the riders and the main commit.
1. Real run once. Paste `revision: <old> -> <new>`, md5 before and after, the `de` block read back, the manifest valid count.
2. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job, one log line).
3. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-de-manifest-rollout`.

## Rollback
Set `status: scraping` and `replica_routing: false` for `de` and roll the manifest out again, **dry run first**, by a new request with its own go. Already-written data is not removed. Triggers: replica read failures on the routed path or unexpected errors for Delaware.

## Not authorized
Any other state (no line may ride along unless the go names it: stop on one); `all`; `legbot_replica`; session rows; a scrape, an archive, a people refresh or a people load; a ddp-sync `timing.de` entry or any ddp-sync config change, PR, deploy or restart; any restart of any service; the broker or its state list; any image build; any recompute; the Delaware refresh commit (OPEN-1408).

## What I check on the Mac side after your report
`git diff <host commit> <the named commit> -- jurisdictions.yaml` against your read-back; the `de` block says `status: live`, `replica_routing: true`, `load_on_fargate: true` (if #652 is in the go) with `legbot_replica` false; every other state's block unchanged except the named riders; the broker's DE readiness line healthy; the Mac api-v3 `/ddp/enrollment` routing shows Delaware; the broker coverage list shows DE `live`.

Tickets: OPEN-1449, OPEN-1023, OPEN-146. Related: OPEN-1250 (#652), OPEN-1441 (#679), OPEN-1328 / BROKER-715 (#640), OPEN-1408.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
