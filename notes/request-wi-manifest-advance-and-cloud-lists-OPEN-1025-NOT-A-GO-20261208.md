# REQUEST (NOT A GO): Wisconsin manifest `probing` to `scraping`, the cloud lists, and the whole-main rollout warning. Step 2 of 3 for Wisconsin. OPEN-1025, OPEN-1401 (the PR ticket), OPEN-1235 (the entry), epic OPEN-146. 2026-12-08, Onboard New States (ONS) helper

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Wisconsin. Ramon's 12-08 decision (PM relay): "Yes, prepare the requests (Recommended)". That prepares the notes; it is not a go for any step. Part 0 is read-only.

## What I need from you
1. **Part 0, read-only, now:** the five reads below.
2. **Part 1 (the rollout), only under a go naming Wisconsin and the lines it carries, and only after the PR in "What must exist first" is merged:** pull exactly the commit the go names, run the rollout script, report.
3. **No ddp-sync change, no ddp-sync restart and no ddp-sync PR is part of this note** (see "The cloud lists": they no longer exist as lists).
4. **After Part 1: one report note**, then stop and wait for `reply-verified-wi-manifest-rollout`.

## Order (three Wisconsin notes; each complete on its own)
1. `request-wi-people-load-OPEN-1025-NOT-A-GO-20261208` (people). 2. **This note** (manifest). 3. `request-wi-first-scrape-OPEN-1025-NOT-A-GO-20261208` (one scrape). Real order rules: the manifest before the scrape (a `probing` state is not a scrape target), people before the scrape. The people load and this rollout are independent of each other. **Rollout on an empty cluster** where possible (the rollout script itself restarts nothing; Part 0b shows what is in flight).

## Why (plain words)
Wisconsin's manifest entry (ddp-open-states #602, merge `3d5ee57`, 12-06) is `status: probing` with every flag false, so ddp-sync scrapes nothing for it and answers 404 to a manual scrape trigger. To scrape Wisconsin once, its entry must say `scraping`. The probe on v156 (revision 153) is YELLOW with no blocking failure; OPEN-1391/#484 is verified at probe level (three vote pages 200 on Fargate, 10 s apart).

## What exactly changes in `jurisdictions.yaml` (my dry run, 12-08, scratch copy of ddp-open-states `origin/main` `0fa4aa6`, `advance-jurisdiction wi scraping --dry-run`)
Four lines, all inside the `wi:` block, nothing else:
* `status`: `probing` -> `scraping`
* `enrollment.people_refresh`: `false` -> `true`
* `archive.enabled`: `false` -> `true`
* `enrollment.cloud_path`: `false` -> `true`

Unchanged by it (it never touches them): `legbot_replica` false, `embedding` false, `replica_routing` false, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal` false, `waf.profile` none (`fargate_safe` true), `quality.diff_cleaner` none, `scrape.timeout_s` 21600 (left as the 6 h default on purpose, OPEN-1235), `scrape.start_filter` false (the Wisconsin bill scraper has no `start=`: every run walks the whole session), `scrape.load_on_fargate` false, `scrape.fargate_max_wait_s` null (the shared 12 h), the chambers block (Senate / Assembly), `status: live`. The validator accepts the result (`validate_jurisdictions.validate`, run by the command before it writes).
What `scraping` does by itself: Wisconsin joins the **weekly people refresh** (Sunday 10:00 UTC; `people_refresh: true`; it reads the host's people checkout, so run the people note first or accept that the refresh loads whatever the checkout holds), the **archive after each scrape** (`archive.enabled`), and the **cloud path** (a scrape runs as a Fargate collection and loads into RDS).

## What must exist first: a manifest PR (needs PR: ticket OPEN-1401)
`advance-jurisdiction` writes `jurisdictions.yaml`; the rollout script takes the file from ddp-open-states `main`. So a PR to ddp-open-states `main` has to be **merged first**, as for Tennessee (#639 `DRAFT (hold)`, OPEN-1026) and Vermont (#615 `DRAFT (hold)`, OPEN-1237): a held draft, then merged by the review session (Review Tickets) at the go.
* **I did not draft it.** A manifest PR is built by a subagent through `/complete-ticket`. I filed the ticket for it: **OPEN-1401** ("Wisconsin: manifest probing -> scraping ... HELD draft PR", parent OPEN-146, blocks OPEN-1025; acceptance = exactly the four lines above). **No PR exists yet** (searched `ddp-open-states` PRs on 12-08: only #602, merged). The PM routes OPEN-1401.
* Merging is not rolling out. Merging puts the four lines on `main`; the host's checkout and ddp-sync read nothing new until your Part 1.

## The cloud lists (what the brief called `cloud_path.jurisdictions` and `memory_backend_jurisdictions`): they are gone, so no ddp-sync PR is needed
I read ddp-sync `main` (`328a5d0`) `config/sync_schedule.yaml` and the deployed commit `b15b758` (the host's, per your 12-08 report `bf84cdc`):
* **WHO the cloud owns is the manifest's `enrollment.cloud_path`, and the S3 memory backend follows it** ("SYNC-157: ... the old yaml floor list `memory_backend_jurisdictions` is gone"; `cloud_path:` carries only the Fargate settings). So **setting `enrollment.cloud_path: true` in the manifest IS the cloud-list change.** No ddp-sync PR, no ddp-sync deploy and no ddp-sync restart for the lists. ddp-sync reads the manifest by file modification time (your 12-08 report: its reload job runs every minute).
* **Timing:** `openstates_scrape.timing` has no `wi` entry. Since SYNC-223 (in `b15b758`: I checked it is an ancestor), **a state at `scraping` with no explicit timing entry is not started by the scheduler** (the entry is the approval); only a manual trigger runs it. So after this rollout **there is no Sunday 02:00 UTC Wisconsin run unless someone adds a `timing.wi` entry** (a ddp-sync PR plus a ddp-sync restart or reload, both production steps; **not part of this request, Ramon decides later**, and the first scrape note says why a day other than Sunday 02:00 may be wanted: a long run, vote pages 10 s apart). Tennessee, Texas, Delaware and West Virginia are `scraping` with no `timing` entry on ddp-sync `main` too (I read the timing block: only ak, ia, md, mn, mt, ok, sd have one among the `scraping` states).
* Part 0e asks you to confirm the held-for-want-of-an-entry line in ddp-sync's log for the other `scraping` states, so we know how it reads.

## Whole-main rollout warning (every manifest line it would carry, at a named main commit)
`rollout-manifest.sh` takes the whole of `origin/main`, not one PR. Computed 12-08 in a scratch clone, not the production checkout:
* ddp-open-states `main` = **`0fa4aa6`** (PR #660 merge). The host's manifest commit = **`418d3ab6645c47f91e57081b1615a67119920214`** (your report on the six-line rollout, 12-08 04:13 UTC; md5 of the host file `dde5309debe22dbdf94252c702ee68d1`).
* **`git diff 418d3ab6 0fa4aa6 -- jurisdictions.yaml` is empty: today a whole-main pull carries 0 manifest lines.** It would pull 6 non-manifest files (`PRIMITIVES.md`, `qa_primitives.py`, `quality_check.py`, `test_open1342_unlabelled_failed_votes.py`, `test_quality_check.py`, `test_quality_check_superseded_votes.py`: #659 and #660).
* **After OPEN-1401's PR merges, the diff must be exactly the four Wisconsin lines above, and nothing else.** That holds only if nothing else lands on `main` in between. Held PRs that would add manifest lines **if merged before the rollout** (open on 12-08, all drafts): #652 (`load_on_fargate` true for every scraping and live state: it would change `wi` too), #640 (removes `enrollment.replica_routing`), #615 (Vermont to scraping), #607 (Minnesota `start_filter`), #606 (Kansas waf), #521 (Nevada live). **Compute `git diff 418d3ab6 <the main commit the go names> -- jurisdictions.yaml` at the dry run, paste it, and stop if it holds any line other than the four.** The go names the exact main commit; the host pulls exactly that commit (as in the Texas note's "pull exactly, then the script").
* Check the host's commit has not moved (`418d3ab6` at 04:13 UTC): if it has, the list is shorter by what was already pulled.
* `rollout-manifest.sh` validates the incoming file with the host's current validator (OPEN-532). The four lines add no field and remove none, so it should pass; say if it does not.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5 (expected `418d3ab6`, `dde5309debe22dbdf94252c702ee68d1`) and the `wi:` block's `status`, `people_refresh`, `archive.enabled`, `cloud_path` as the host file reads (expected `probing`, false, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held (12-08 14:31 UTC: `ma`, `sc`, `mn`, `mt`). The rollout does not restart anything, but I want the picture.
0c. The next scheduled starts of each state (Sunday 12-13 02:00 UTC for the weekly states; WA 02:30, USA 03:00, PA 04:00 nightly; weekly slots 12:00 UTC).
0d. `python3 check-jurisdiction-drift.py` on the host as it stands (expected clean) so any drift after is yours to see.
0e. In ddp-sync's log: the line a `scraping` state without a timing entry produces (`held ... SYNC-223`), for any one state (Tennessee, Texas or Delaware), so we know it reads as expected.

## Part 1. The rollout (only under a go naming Wisconsin and the lines)
**Gates:** the PR for OPEN-1401 merged (name its merge commit); the go names the exact main commit; the dry-run diff shows only the four lines (or exactly the lines the go lists); not within 10 minutes of Sunday 02:00 UTC or of a nightly start; the rollout script's own dry run first; the restore point recorded (the previous manifest file and its md5).
1. Pull exactly the named commit, run the **dry run** of the rollout script, paste the `jurisdictions.yaml` diff.
2. **Trial** the validator and the drift check with a throwaway worktree of the core pin as `OPENSTATES_CORE_ROOT` (as in your 12-08 six-line trial; do not point it at the stale nested core checkout), paste the result.
3. Real run once. Paste `revision: 418d3ab6 -> <commit>`, the md5 before and after, `wi` block read back, and the manifest valid count (52 valid on 12-08 plus nothing new: Wisconsin already counted).
4. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job; one log line).
5. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-wi-manifest-rollout`.

## Rollback
The host's previous manifest file (md5 `dde5309debe22dbdf94252c702ee68d1`, commit `418d3ab6`) restored by a **new request with its own go** (revert PR on `main`, or the file put back). Harmless in between: with no `timing.wi` entry and no manual trigger nothing runs for Wisconsin.

## Not authorized
Any state other than Wisconsin (no other line may ride along: stop on one); `legbot_replica`, `embedding`, `replica_routing`, search refresh, `status: live`; a `timing.wi` entry or any ddp-sync config change, PR, deploy or restart; a scrape, archive, people refresh or load; session rows; the broker or its state list; Voatz; any image build; any recompute.

## What I check on the Mac side after your report
The `wi` block on `origin/main` against your read-back; `check-jurisdiction-drift.py --matrix` on a scratch copy at the same commit (Wisconsin in the people-refresh, archive and cloud-path columns, nowhere else); that the people note's load, if done, is read by the next people refresh without a diff; and the ticket and plan lines.

Tickets: OPEN-1025, OPEN-1401 (the PR), OPEN-1235 (entry, merged #602). Related: OPEN-1111 (the 12 h limit), SYNC-157 and SYNC-223 (the lists and the timing guard), OPEN-532 (validator caveat).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
