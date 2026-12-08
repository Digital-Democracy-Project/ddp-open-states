# UPDATE (NOT A GO): Indiana manifest rollout, riders named in the go, rollback, current host commit. Updates 8223974. OPEN-1085 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**This is an update, not a go.** It changes nothing that runs. The held request `request-in-manifest-advance-and-cloud-lists-OPEN-1085-NOT-A-GO-20261208` (8223974) predates the New Jersey, Connecticut and West Virginia notes (bd8ba7e + c2aec9d, eda5a09 + 28d4cf4, cc6fb15) and the 12-08 decisions. Where this note and 8223974 differ, this note wins; everything else in 8223974 stands. Part 0 of 8223974 is still the only thing that runs now (read-only), with the additions below.

## What I need from you
Nothing new to run. This only changes what the future go must say. (Optional read-only additions to 8223974's Part 0: 0f and 0g below.)

## Corrections to 8223974
1. **"and cloud lists" in its title is stale.** ddp-sync has no cloud lists any more: SYNC-157 (ddp-sync f1059b9) removed `cloud_path.jurisdictions` and `memory_backend_jurisdictions`; the manifest's `enrollment.cloud_path` decides (same correction as 25e46cb for Connecticut). No ddp-sync edit, PR or restart is part of the Indiana manifest rollout. The one ddp-sync item left is `openstates_scrape.timing.in`: absent, so Indiana runs by manual trigger only (SYNC-223) until a later ddp-sync PR plus restart, wanted only after the first scrape has loaded and been checked. Not part of any request.
2. **"BLOCKED on Ramon-only inputs and on a manifest PR that does not exist" is stale.** The four inputs were accepted 12-08 (ea5470a). The manifest PR exists: ddp-open-states **#666**, a DRAFT (head `a985861e`; it was `cd0413d0` when ea5470a was written; `a985861e` adds only one test), built with `advance-jurisdiction in scraping`. It is not merged; the request is "held for the merge of #666 and Ramon's own go", like New Jersey's.
3. **The people load is DONE** (step 1 of 3): prod report c5c4da8 under Ramon's own go 0dba319 (346 created, 0 updated, people fork 552ca6a5), read back by 8d6e156. So the order is now: people (done) -> **this manifest rollout** -> first scrape per 0226d2f.

## What exactly changes (#666's diff, unchanged)
Four lines in the `in:` block, nothing else: `status` probing -> scraping; `enrollment.people_refresh` false -> true; `archive.enabled` false -> true; `enrollment.cloud_path` false -> true. Unchanged and must stay so: **`legbot_replica` false and `replica_routing` false** (Ramon 12-08: only 2027 LegBot summaries; Indiana's current 2026 short-session bills get no LegBot; if the dry run shows either one changing, STOP), `embedding`, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal`, `status: live`, `scrape.timeout_s` 21600, `scrape.start_filter` false, `votes_scraper` false, `load_on_fargate` false, `api_keys: [INDIANA_API_KEY]`. #666 now carries a test pinning exactly this (`test_indiana_is_a_scraping_entry_and_nothing_further`).
Open, not shown by any note: whether the archive/db task has `INDIANA_API_KEY` (bill versions are PDFs through the same keyed API). If the first archive gets a 401 or 403, report the line; it is a ticket, not a retry.

## The riders are named in the go (Ramon 12-08, relayed by the PM session: "Name them in the go (Recommended)"; a decision, NOT a go)
The future go note must name **the exact main commit and the riders**; no cherry-pick or manifest-only PR will be made. Re-verified 12-08 (late):
* Host manifest commit used: **`783cc6c06915b1b16679f0cfe07caf9b031ddf30`**, the one the newest settings-release report names (Wisconsin, 12-08 15:53 UTC, md5 `55013915fe82f793bfc703eb92677952`); no later release report exists on this branch. If the host has moved, the list is shorter.
* ddp-open-states `origin/main` = **`a4819b5`** (merge of #676). `git log 783cc6c0..origin/main -- jurisdictions.yaml` shows only 24c8b11 (#664) and 76d7b27 (#676): no new manifest merge since the New Jersey and Connecticut notes.
1. **Florida `fl`, #664**, merge `eb28f440c6934fedf4dfee9016b343ed357d9a13`: `quality.accepted_unmatched_voters` with three names (Robinson, Alvarez, Holley), **4 lines**. Data only.
2. **Illinois `il`, #676**, merge `a4819b574353013fec5fe5eb37520c4fe189ceba`: `votes.named_votes_source: legiscan` plus a 6-line header comment, **7 lines**. Rolled out alone it does nothing on the host (Illinois is `probing`, no cloud path, no timing). It is NOT a go for Illinois's scrape, key or task-definition change.
**The dry run must show exactly: the four Indiana lines + the 4 Florida lines + the 7 Illinois lines (15 lines), nothing else. Any other line = STOP and report.** If any held PR below merges first, its lines go in the go or you stop.

## Whole-main list: every open ddp-open-states PR touching `jurisdictions.yaml` now (gh pr list + files, 12-08 late; all DRAFTS, none merged)
#678 (West Virginia switch on), #675 (Connecticut), #674 (California), #672 (New Jersey), **#666 (Indiana, this)**, #663 (New Hampshire), #652 (`load_on_fargate` true for every scraping and live state: **changes the `in` block too once `in` is `scraping`**), #640 (remove `enrollment.replica_routing`), #615 (Vermont), #607 (Minnesota `start_filter`), #606 (Kansas waf profile). Each would ride along if merged before the rollout.

## #640 and #666
BROKER-715 WAS RELEASED (ddp-broker-py notes e155462a: broker `efee31c0` live 12-06 19:23 to 19:27 UTC), so #640's hold condition (OPEN-1328) is met. #640 is still stale and conflicts with main on its own; whichever of #666 and #640 merges second takes a rebase. **After #640 the `in:` block must carry no `replica_routing` line** (the validator rejects it). If `replica_routing` appears in the dry-run diff, #640 rode along: STOP.

## Rollback (copied from the New Jersey and Connecticut notes, plus one sentence)
The host's previous manifest file (md5 recorded in Part 0a) is restored by a **new request with its own go**; or revert the merge commit of #666 on main and run a new whole-main rollout (dry run first). **A revert does NOT undo what already happened: the loaded people (346) stay loaded, and an enabled archive and any scraped data stay.** Harmless in between: with no `timing.in` entry and no manual trigger nothing runs for Indiana.

## Part 0 additions (read-only, no go needed)
0f. The host's `in:` block as it reads now (`status`, `people_refresh`, `archive.enabled`, `cloud_path`, `legbot_replica`, `replica_routing`; expected `probing`, false, false, false, false, false) and the host commit and md5 (expected `783cc6c0`, `55013915...`).
0g. Whether `INDIANA_API_KEY` is on the archive/db task definition and on the collection task (names only, never a value).

## Not authorized (unchanged)
The list in 8223974 stands. The Illinois and Florida rider lines are not a go for any Illinois or Florida step. This note authorizes nothing.

Tickets: OPEN-1085, OPEN-146. Related: SYNC-157 and SYNC-223, OPEN-1328 / BROKER-715 (#640), OPEN-1405 (#664), OPEN-1421 (#676).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
