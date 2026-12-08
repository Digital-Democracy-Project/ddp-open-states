# REQUEST (NOT A GO, HELD for the merge of #672 and Ramon's own go): New Jersey manifest `probing` to `scraping`, and the whole-main rollout warning. Step 2 of 3 for New Jersey. OPEN-1029 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming New Jersey, the lines it carries and the exact main commit. Ramon has given no go for any New Jersey production step. **Part 0 is read-only and needs no go. The dry run (Part 1) and the rollout (Part 2) run only under go notes quoting Ramon.**

## What I need from you
1. **Part 0, read-only, now:** the six reads below (paste the lines).
2. **Part 1 (dry run) and Part 2 (the rollout): NOT YET.** Do nothing until (a) ddp-open-states #672 is merged by Review Tickets or Ramon, (b) the people load (step 1, request 24b6e09) is DONE and read back, and (c) a go note names New Jersey, the lines and the exact main commit (it can only name a commit that includes #672's merge). I will post a one-line update note when (a) and (b) are done.
3. **No ddp-sync change, restart or PR is part of this note** (the cloud list is the manifest flag; see below).
4. After Part 2 (later): one report note, then stop and wait for `reply-verified-nj-manifest-rollout`.

## Order (three New Jersey notes; each complete on its own)
1. `request-nj-people-load-OPEN-1029-NOT-A-GO-20261208` (24b6e09). 2. **This note** (settings). 3. `request-nj-first-scrape-OPEN-1029-NOT-A-GO-20261208` (5bb216f). Real order rules: people before settings, settings before the scrape (a `probing` state is not a scrape target and answers 404; a state with no legislators in production answers 409).

## Why (plain words)
New Jersey's manifest entry (OPEN-1295) is `status: probing` with every flag false, so ddp-sync scrapes nothing for it and answers 404 to a manual trigger. To scrape New Jersey once, its entry must say `scraping`. The held draft is ddp-open-states **#672** (DRAFT, head `6be9c6d518ffb3afb18904f0d37faeb62d4e1297`, author account agent-smith-ddp; built with `advance-jurisdiction nj scraping`).

## What exactly changes in `jurisdictions.yaml` (#672's diff, dry run in its body, 12-08)
Four lines, all inside the `nj:` block, nothing else:
* `status`: `probing` -> `scraping`
* `enrollment.people_refresh`: `false` -> `true`
* `archive.enabled`: `false` -> `true`
* `enrollment.cloud_path`: `false` -> `true`

Unchanged by it: **`legbot_replica` false and `replica_routing` false** (LegBot for New Jersey's 2026-27 session is parked: Ramon's call, keep it OFF; this rollout must not change either; if the dry run shows either one changing, STOP), `embedding`, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal` (all false), `status: live`, `scrape.timeout_s` 21600, `scrape.start_filter` false (the New Jersey scraper takes no `start=`: every run walks the whole session), `votes_scraper` false, `load_on_fargate` false, `api_keys: []`.
The four inputs Ramon accepted on 12-08 (the PM's relay of his pop-up answer "Accept all four (Recommended)": value only, NOT a go): `waf.profile` `none`; `waf.fargate_safe` `true`; `quality.diff_cleaner` `none` (not measured: no New Jersey text is stored yet; a later manifest PR if the text checks need a cleaner); chambers Senate / Assembly (site navigation; the legislature page itself not re-read). No review marker was left in the block, so the PR changed none of them.
What `scraping` does by itself: New Jersey joins the **weekly people refresh** (Sunday 10:00 UTC; it reads the host's people checkout, so the people load goes first), the **archive after each scrape**, and the **cloud path** (a scrape runs as a Fargate collection and loads into RDS). The archive task's need for a key is not shown by any note (`api_keys: []`, probe gate B "no credentials needed"); if the first archive gets a 401 or 403, report the line; it is a ticket, not a retry.

## The cloud lists: gone, no ddp-sync PR needed
As in the Wisconsin and Indiana notes (56641a2f, 8223974): who the cloud owns is the manifest's `enrollment.cloud_path` (SYNC-157), so the manifest flag IS the list change. **Timing:** `openstates_scrape.timing` has no `nj` entry, and since SYNC-223 a `scraping` state with no timing entry is not started by the scheduler: only a manual trigger runs it. So after this rollout there is no Sunday run for New Jersey; a `timing.nj` entry is a later ddp-sync PR plus restart, **not part of this request**, wanted only after the first scrape has loaded and been checked.

## WHOLE-MAIN WARNING (every manifest line a rollout carries, and every PR that could ride along)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit, not one PR (as in the Texas and Maryland warnings, b2adb59 and a50deae). Computed 12-08 in a scratch clone:
* **The host's manifest commit, as the newest settings-release report names it:** `783cc6c06915b1b16679f0cfe07caf9b031ddf30` (Wisconsin release, 12-08 15:53 UTC; md5 of the host file `55013915fe82f793bfc703eb92677952`; report `report-wi-settings-released-and-first-scrape-started-OPEN-1025-20261208`). If the host has moved since, the list is shorter.
* **ddp-open-states `main` today = `a4819b5` (12-08 16:42 UTC).** `git diff 783cc6c0 a4819b5 -- jurisdictions.yaml` is **11 added lines, two states, nothing else**:
  1. **Florida `fl`:** `quality.accepted_unmatched_voters` with three names (Robinson, Alvarez, Holley) and comments (#664, OPEN-1405). Wisconsin's go update (a830be1) covered these four lines, but the release ran at `783cc6c0`, so they are **not on the host yet** and would ride along. They have no go of their own for this rollout.
  2. **Illinois `il`:** `votes.named_votes_source: legiscan` and its comment block (#676, OPEN-1421, merge a4819b5). **No go covers it; it needs a LegiScan key on the collection task** (a production step). It would ride along.
  So **a whole-main pull today carries those 11 lines before it carries any New Jersey line.** The dry run must name them; the go must either name them (with Ramon's own words) or you stop. (Alternative for Ramon: a cherry-pick/manifest-only PR; his choice, not mine.)
* **Open ddp-open-states PRs that touch `jurisdictions.yaml` on 12-08 (all DRAFTS; none merged; each would ride along if merged before the rollout):** #678 West Virginia switch on (`status live`, `replica_routing true`), **#672 New Jersey (this one)**, #675 Connecticut probing to scraping, #674 California probing to scraping, #666 Indiana probing to scraping, #663 New Hampshire probing to scraping, #652 `load_on_fargate` true for every scraping and live state (**changes the `nj` block too, once nj is `scraping`**), #640 remove `enrollment.replica_routing` everywhere (held until BROKER-715 is released), #615 Vermont, #607 Minnesota `start_filter`, #606 Kansas waf. **Merged to main since the host's commit and carrying manifest lines: only #664 (Florida) and #676 (Illinois), above.**
* **After #672 merges, the diff `git diff <host commit> <the go's main commit> -- jurisdictions.yaml` must be exactly the four New Jersey lines plus whatever the go names** (the 11 lines above unless Ramon says otherwise). **The dry run must name every line it would change, and you STOP if any line is not exactly the four New Jersey lines or a line already approved by its own go note.** Check the host's commit has not moved. If main moved after the go, STOP and report the new lines.
* The script validates the incoming file with the INCOMING validator (OPEN-532 fixed; RUNBOOK "Rolling out a merged change of the state list"), so a validator change in the same range no longer needs "pull first, then the script". Still say if the validator or the drift check fails.

## The #672 / #640 collision
#640 (OPEN-1328, deletes `enrollment.replica_routing` from every entry and makes the validator reject the key) and #672 both edit `jurisdictions.yaml`. A trial merge on 12-08 (scratch worktree on main `a4819b5`): **no conflict inside the `nj:` block**, but #640 is already out of date against main (6 conflict hunks that exist with or without #672: other states' blocks). Whichever merges second merges main in and keeps BOTH sets of changes: after #640, #672's `nj` block must carry no `replica_routing` line (the validator rejects it); after #672, #640 drops the line from the `nj` block as from all others. #640 is held until BROKER-715 is released (Ramon 12-06), so #672 is expected to go first and #640's author rebases. This is the PM / Review Tickets merge order, not yours; it matters to you only because the dry run must show the file as it will be: if `replica_routing` is a line in the diff, #640 rode along: STOP.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5 (expected `783cc6c0`, `55013915fe82f793bfc703eb92677952`), and the `nj:` block as the host file reads: `status`, `people_refresh`, `archive.enabled`, `cloud_path`, `legbot_replica`, `replica_routing` (expected `probing`, false, false, false, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held.
0c. The next scheduled starts (Sunday 02:00 UTC weekly states; WA 02:30, USA 03:00, PA 04:00 nightly; weekly slots 12:00 UTC).
0d. Whether any held PR's lines are already on the host (in particular Florida's `accepted_unmatched_voters` and Illinois's `named_votes_source`; expected no).
0e. If you can compute it from the host's clone after `git fetch`: `git diff <host commit> origin/main -- jurisdictions.yaml` summarized by state (state, key, old -> new): the lines a rollout would change today.
0f. `python3 check-jurisdiction-drift.py` on the host as it stands (expected clean).

## Part 1. Dry run (NOT YET; only under a go naming New Jersey and the main commit)
**Gates before the write (stop if any fails):** #672 merged (name its merge commit); the go names the exact main commit and it includes #672; the code is what the go says (`git rev-parse`); the people load DONE and read back; **nothing in flight; no ddp-sync job in the last 10 to 12 minutes**; not within 10 minutes of Sunday 02:00 UTC or a nightly start; restore marker recorded (the host's current manifest commit, file and md5, and "now").
1. Pull exactly the named commit and run `rollout-manifest.sh --dry-run`. **Print the exact lines; do not commit anything.** Paste the `jurisdictions.yaml` diff against the host's commit.
2. **STOP and report if any line is not exactly the four New Jersey lines (or lines already approved by their own go notes).** Report whether the validator and the drift check pass.
3. Trial the drift check with a throwaway worktree of the core pin as `OPENSTATES_CORE_ROOT` (not the stale nested core checkout), paste the result.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after Part 1's dry run is read by me and a go names New Jersey, the four lines, any other line it approves, and the main commit.
1. Real run once. Paste `revision: <old> -> <new>`, md5 before and after, the `nj` block read back, the manifest valid count.
2. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job, one log line).
3. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-nj-manifest-rollout`.

## Rollback
The host's previous manifest file (md5 recorded in Part 0a) restored by a **new request with its own go**. Harmless in between: with no `timing.nj` entry and no manual trigger nothing runs for New Jersey.

## Not authorized
Any state other than New Jersey (no other line may ride along unless the go lists it: stop on one); `legbot_replica`, `replica_routing`, `embedding`, search refresh, `status: live`, routing, Voatz; a `timing.nj` entry or any ddp-sync config change, PR, deploy or restart; a scrape, an archive, a people refresh or a people load; session rows; the broker or its state list; any image build; any recompute.

## What I check on the Mac side after your report
`git diff <host commit> <the named commit> -- jurisdictions.yaml` against your read-back; the `nj` block says `scraping` with `people_refresh`, `archive.enabled` and `cloud_path` true and `legbot_replica` and `replica_routing` false; every other state's block unchanged (except lines the go names); `check-jurisdiction-drift.py --matrix` on a scratch copy at the same commit (New Jersey in the people-refresh, archive and cloud-path columns, nowhere else), with ddp-sync on the host commit; ddp-sync needs no list edit (SYNC-146; `cloud_path` is in the manifest); no `timing.nj` entry yet: manual trigger only (SYNC-223) until after the first scrape.

Tickets: OPEN-1029, OPEN-1295 (the entry), OPEN-146. Related: SYNC-157 and SYNC-223, OPEN-532, OPEN-1328 / BROKER-715 (#640), OPEN-1250 (#652).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
