# REQUEST (NOT A GO, HELD for the merge of #675 and Ramon's own go): Connecticut manifest `probing` to `scraping`, and the whole-main rollout warning. Step 2 of 3 for Connecticut. OPEN-1031 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Connecticut, the lines it carries and the exact main commit. Ramon has given no go for any Connecticut production step. **Part 0 is read-only and needs no go. The dry run (Part 1) and the rollout (Part 2) run only under go notes quoting Ramon.**

## What I need from you
1. **Part 0, read-only, now:** the six reads below (paste the lines).
2. **Part 1 (dry run) and Part 2 (the rollout): NOT YET.** Do nothing until (a) ddp-open-states #675 is merged by Review Tickets or Ramon, (b) the people load (step 1, request 22b5d41) is DONE and read back, and (c) a go note names Connecticut, the lines and the exact main commit (it can only name a commit that includes #675's merge). I will post a one-line update note when (a) and (b) are done.
3. **No ddp-sync change, restart or PR is part of this note** (the two cloud lists no longer exist; see below).
4. After Part 2 (later): one report note, then stop and wait for `reply-verified-ct-manifest-rollout`.

## Order (three Connecticut notes; each complete on its own)
1. `request-ct-people-load-OPEN-1031-NOT-A-GO-20261208` (22b5d41). 2. **This note** (settings). 3. `request-ct-first-scrape-OPEN-1031-NOT-A-GO-20261208` (f45149e). Real order rules: people before settings, settings before the scrape (a `probing` state is not a scrape target and answers 404; a state with no legislators in production answers 409).

## The first scrape waits for scrapers #503 (Ramon's call; recommended: wait)
Settings can be rolled out without it, but the **first scrape** (f45149e) should not run until openstates-scrapers **#503** (OPEN-1434; head 6997553a; NOT merged; keeps each roll call's PDF header text in `extras`) is merged and in a new image. Without it the scrape stores every Connecticut vote as `passage` with only "Senate/House Roll Call Vote N" as its text (11 of the probe's 20 "passage" votes failed), the header text the motion rules and the scorecard rules (BROKER-741) need is thrown away, and a second whole-session scrape is then needed. **Recommendation: wait for #503 and the image. Whether to wait is Ramon's call**; the go for the first scrape must name the image. The settings rollout in this note does not start a scrape (no `timing.ct`), so it may be released earlier or later without harm; its only effect is that the weekly people refresh and the archive hook include Connecticut.

## Why (plain words)
Connecticut's manifest entry (OPEN-1347) is `status: probing` with every flag false, so ddp-sync scrapes nothing for it and answers 404 to a manual trigger. To scrape Connecticut once, its entry must say `scraping`. The held draft is ddp-open-states **#675** (DRAFT, head `5820f4b2bbcc7c42b56fa35440dd6aab4a69d173`, author account agent-smith-ddp; built with `advance-jurisdiction ct scraping`).

## What exactly changes in `jurisdictions.yaml` (#675's diff, read with `gh pr diff 675` on 12-08)
Four lines, all inside the `ct:` block, nothing else in that file (the PR's second file is a test, below):
```
-  status: probing
+  status: scraping
-    enabled: false          (archive)
+    enabled: true
-    people_refresh: false   (enrollment)
+    people_refresh: true
-    cloud_path: false       (enrollment)
+    cloud_path: true
```
**Unchanged by it (the block read on main `a4819b5`): `legbot_replica: false` and `replica_routing: false`.** LegBot for Connecticut stays OFF (Ramon's call); this rollout must not change either; if the dry run shows either one changing, STOP. Also unchanged: `embedding`, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal` (all false), `status: live`, `scrape.timeout_s` 21600 (not a measured value), `scrape.votes_scraper` true, `scrape.start_filter` false (the Connecticut bills scraper takes no `start=`: every run walks the whole session), `load_on_fargate` false, `api_keys: []`.
**The four inputs Ramon accepted on 12-08** (the PM's relay of his pop-up answer "Accept all four (Recommended)": value only, NOT a go; the PR changed none of them): `waf.profile` `none`; `waf.fargate_safe` `true` (**for the https host only**: the v114 save of www.cga.ct.gov answered 200; Connecticut's versions and votes need FTP on `ftp.cga.ct.gov`; the FTP rule is in (OPEN-1041) and the v158 re-probe on 12-08 passed gate D over FTP for 3 bills and 20 votes, but the FTP paths under a full scrape are unproven; `cloud_path: true` presumes `fargate_safe` true); `quality.diff_cleaner` `none` (not measured until Connecticut text is read); chambers Senate / House. No `NEEDS HUMAN REVIEW` marker is left in the block.
What `scraping` does by itself: Connecticut joins the **weekly people refresh** (Sunday 10:00 UTC; it reads the host's people checkout, so the people load goes first), the **archive after each scrape**, and the **cloud path**. No key is shown for the archive task (`api_keys: []`, "no cookie, no credentials" in OPEN-1347 from the scraper source); not verified for the archive task. If the first archive gets a 401 or 403, report the line; it is a ticket, not a retry.

### The test in #675 (why it matters at the go)
The existing test `test_connecticut_is_a_probing_entry_that_enrolls_nothing` pinned `probing` and failed on the PR's first head (`4f49215f`), as the OPEN-1031 comment of 12-08 said it would ("fails on purpose and must be updated at the go"). **The follow-up commit already in head `5820f4b2` renames it `test_connecticut_is_a_scraping_entry_and_nothing_further` and asserts the new entry** (status scraping; `archive.enabled` true; exactly `people_refresh` and `cloud_path` on of the 9 enrollment switches; waf none / fargate_safe true; diff_cleaner none; chambers Senate / House). So **the head named here already carries the test update; nothing further is needed from the author unless the PR is changed again.** (PR body: five test files 356 passed, `test_new_jurisdiction.py` 39 passed, validator OK 52, drift check OK 52 at that head; I did not re-run them for this note.) If main moves and the test file conflicts, the merge keeps the renamed test.

## The two ddp-sync cloud lists: they no longer exist; no ddp-sync PR is needed (evidence)
The Connecticut first-scrape request (f45149e) and the onboarding template say "ddp-sync's two cloud lists need `ct`" (`cloud_path.jurisdictions` and `memory_backend_jurisdictions`). **That is out of date.** Read on 12-08 from ddp-sync `origin/main` (`328a5d0`):
* `config/sync_schedule.yaml` lines 437-439: "SYNC-157: WHO the cloud owns is the manifest's enrollment.cloud_path, and the S3 memory backend follows it (the old yaml floor list `memory_backend_jurisdictions` is gone)"; line 479: "WHO is the manifest's enrollment.cloud_path (the S3 memory backend follows it); no list here"; lines 45-48: the only per-state map left is `openstates_scrape.timing` (WHEN, never WHO) and **"a per-state list put back here is refused at load"** (`jurisdiction_enrollment.check_removed_keys`; test `tests/test_sync_157_no_state_lists.py`).
* `pipelines/openstates_scrape.py` line 545: `listed = enrolled("cloud_path", None, ...)  # SYNC-157: the manifest only, no yaml list`.
* SYNC-157 (merge `f1059b9`) and SYNC-223 (merge `30d0da9`) are ancestors of `b15b758`, the ddp-sync commit the prod agent's 12-08 reports name as deployed (checked with `git merge-base --is-ancestor`). The Wisconsin and Indiana notes (56641a2f, 8223974) say the same and Wisconsin's rollout needed no ddp-sync change.
So **exactly what is needed from ddp-sync: nothing for the lists.** The manifest's `enrollment.cloud_path: true` IS the list. The one ddp-sync setting that is not covered is **timing**: `openstates_scrape.timing` has no `ct` entry, and since SYNC-223 a `scraping` state with no timing entry is not started by the scheduler, so after this rollout Connecticut runs only by manual trigger. A `timing.ct` entry is a later ddp-sync PR plus restart, wanted only after the first scrape has loaded and been checked; **not part of this request**. (Part 0d asks you to confirm from the host's own ddp-sync that no list exists there.)

## WHOLE-MAIN WARNING (every manifest line a rollout carries, and every PR that could ride along)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit, not one PR (as in the Texas, Maryland and New Jersey warnings, b2adb59, a50deae, bd8ba7e). Computed 12-08 in a scratch clone:
* **The host's manifest commit, as the newest settings-release report names it:** `783cc6c06915b1b16679f0cfe07caf9b031ddf30` (Wisconsin release, 12-08 15:53 UTC; md5 of the host file `55013915fe82f793bfc703eb92677952`; `report-wi-settings-released-and-first-scrape-started-OPEN-1025-20261208`, 64a36cd). I found no later settings-release report on any of the three branches. If the host has moved since, the list is shorter.
* **ddp-open-states `main` today = `a4819b5` (12-08 16:42 UTC).** `git diff 783cc6c0 a4819b5 -- jurisdictions.yaml` is **11 added lines, two states, nothing else** (18 commits in the range, the others carry no manifest line):
  1. **Florida `fl`:** `quality.accepted_unmatched_voters` with three names (Robinson, Alvarez, Holley) and comments (#664, OPEN-1405). Wisconsin's go update covered these lines, but the release ran at `783cc6c0`, so they are **not on the host yet** and would ride along.
  2. **Illinois `il`:** `votes.named_votes_source: legiscan` and its comment block (#676, OPEN-1421, merge a4819b5). **No go covers it; it needs a LegiScan key on the collection task** (a production step). It would ride along.
  **A whole-main pull today therefore carries those 11 lines before it carries any Connecticut line. These two riders are Ramon's call (parked, not decided here): the go must name them in his own words, or a manifest-only / cherry-pick PR is wanted instead. If the go names neither, you STOP at the dry run.**
* **Open ddp-open-states PRs that touch `jurisdictions.yaml` on 12-08 (re-checked against main `a4819b5` with `gh pr list` and `gh pr diff --name-only`; all DRAFTS; none merged; the same eleven as in the New Jersey note; each would ride along if merged before the rollout):** #678 West Virginia switch on (`status live`, `replica_routing true`), #675 Connecticut (this one), #674 California probing to scraping, #672 New Jersey probing to scraping, #666 Indiana probing to scraping, #663 New Hampshire probing to scraping, #652 `load_on_fargate` true for every scraping and live state (**changes the `ct` block too, once ct is `scraping`**), #640 remove `enrollment.replica_routing` everywhere (held until BROKER-715 is released), #615 Vermont, #607 Minnesota `start_filter`, #606 Kansas waf. **Merged to main since the host's commit and carrying manifest lines: only #664 (Florida) and #676 (Illinois), above.**
* **After #675 merges, `git diff <host commit> <the go's main commit> -- jurisdictions.yaml` must be exactly the four Connecticut lines plus whatever the go names** (the 11 lines above unless Ramon says otherwise). **The dry run must name every line it would change, and you STOP if any line is not exactly the four Connecticut lines or a line already approved by its own go note.** Check the host's commit has not moved. If main moved after the go, STOP and report the new lines.
* The script validates the incoming file with the INCOMING validator (OPEN-532 fixed; RUNBOOK "Rolling out a merged change of the state list"). Still say if the validator or the drift check fails.

## The #640 / #675 collision (trial merge, 12-08)
Scratch worktree on main `a4819b5` (removed afterwards; never the production checkout): #675 merged cleanly onto main (no conflict). Then #640 (head merged with that result): **one conflicted file, `jurisdictions.yaml`, six hunks, all in other states' blocks (nv, ok, me, ia, md, ar); NO conflict inside the `ct:` block.** Those six conflicts exist with or without #675: #640 is out of date against main. **One trap found:** #640's base predates the Connecticut entry (added 12-08 04:15 UTC), so #640 does not know `ct`: after both merge, the `ct` block **still carries `replica_routing: false`** (read in the merged result), and #640's validator would reject the key. So whichever merges second must drop `replica_routing` from `ct` by hand (as for every state added since #640's base). #640 is held until BROKER-715 is released (Ramon 12-06), so #675 is expected to go first and #640's author rebases. This is the PM / Review Tickets merge order, not yours; it matters to you only because the dry run must show the file as it will be: **if `replica_routing` appears as a line in the diff, #640 rode along: STOP.**

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5 (expected `783cc6c0`, `55013915fe82f793bfc703eb92677952`), and the `ct:` block as the host file reads: `status`, `people_refresh`, `archive.enabled`, `cloud_path`, `legbot_replica`, `replica_routing` (expected `probing`, false, false, false, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held.
0c. The next scheduled starts (Sunday 02:00 UTC weekly states; WA 02:30, USA 03:00, PA 04:00 nightly; weekly slots 12:00 UTC).
0d. Whether any held PR's lines are already on the host (in particular Florida's `accepted_unmatched_voters` and Illinois's `named_votes_source`; expected no), and that the host's ddp-sync `config/sync_schedule.yaml` has no per-state cloud list and no `openstates_scrape.timing.ct` entry (expected both absent; the commit it runs, expected `b15b758` or newer).
0e. If you can compute it from the host's clone after `git fetch`: `git diff <host commit> origin/main -- jurisdictions.yaml` summarized by state (state, key, old -> new): the lines a rollout would change today.
0f. `python3 check-jurisdiction-drift.py` on the host as it stands (expected clean).

## Part 1. Dry run (NOT YET; only under a go naming Connecticut and the main commit)
**Gates before the write (stop if any fails):** #675 merged (name its merge commit); the go names the exact main commit and it includes #675; the code is what the go says (`git rev-parse`); the people load DONE and read back; **nothing in flight; no ddp-sync job in the last 10 to 12 minutes**; not within 10 minutes of Sunday 02:00 UTC or a nightly start; restore marker recorded (the host's current manifest commit, file and md5, and "now").
1. Pull exactly the named commit and run `rollout-manifest.sh --dry-run`. **Print the exact lines; do not commit anything.** Paste the `jurisdictions.yaml` diff against the host's commit.
2. **STOP and report if any line is not exactly the four Connecticut lines (or lines already approved by their own go notes).** Report whether the validator and the drift check pass.
3. Trial the drift check with a throwaway worktree of the core pin as `OPENSTATES_CORE_ROOT` (not the stale nested core checkout) and paste the result.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after Part 1's dry run is read by me and a go names Connecticut, the four lines, any other line it approves, and the main commit.
1. Real run once. Paste `revision: <old> -> <new>`, md5 before and after, the `ct` block read back, the manifest valid count.
2. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job, one log line).
3. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-ct-manifest-rollout`.

## Rollback
The host's previous manifest file (md5 recorded in Part 0a) restored by a **new request with its own go**. Harmless in between: with no `timing.ct` entry and no manual trigger nothing runs for Connecticut (the Sunday 10:00 UTC people refresh would include it, which is why the people load goes first).

## Not authorized
Any state other than Connecticut (no other line may ride along unless the go lists it: stop on one); `legbot_replica`, `replica_routing`, `embedding`, search refresh, `status: live`, routing, Voatz; a `timing.ct` entry or any ddp-sync config change, PR, deploy or restart; a scrape, an archive, a people refresh or a people load; session rows; the broker or its state list; any image build; any recompute.

## What I check on the Mac side after your report
`git diff <host commit> <the named commit> -- jurisdictions.yaml` against your read-back; the `ct` block says `scraping` with `people_refresh`, `archive.enabled` and `cloud_path` true and `legbot_replica` and `replica_routing` false; every other state's block unchanged (except lines the go names); `check-jurisdiction-drift.py --matrix` on a scratch copy at the same commit (Connecticut in the people-refresh, archive and cloud-path columns, nowhere else), with ddp-sync on the host commit; no `timing.ct` entry yet: manual trigger only (SYNC-223) until after the first scrape.

Tickets: OPEN-1031, OPEN-1347 (the entry), OPEN-1434 (#503), BROKER-741, OPEN-146. Related: SYNC-157 and SYNC-223, OPEN-532, OPEN-1328 / BROKER-715 (#640), OPEN-1250 (#652), OPEN-1041 (FTP rule).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
