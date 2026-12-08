# REQUEST (NOT A GO): New Hampshire manifest `probing` to `scraping` (rollout only after the held PR is merged by Review Tickets at a go). Step 2 of 3 for New Hampshire. OPEN-1030, OPEN-1403 (the PR ticket), epic OPEN-146. 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming New Hampshire. Ramon's 12-08 decision (PM relay) was to PREPARE the requests; it is not a go for any step. Part 0 is read-only.

## What I need from you
1. **Part 0, read-only, now:** the reads below.
2. **Part 1 (the rollout), only under a go naming New Hampshire and the lines it carries, and only after the PR in "What must exist first" is merged:** pull exactly the commit the go names, run the rollout script, report.
3. **No ddp-sync change, restart or PR is part of this note** (cloud lists are the manifest's `cloud_path` now; see below).
4. **After Part 1: one report note**, then stop and wait for `reply-verified-nh-manifest-rollout`.

## Order (three New Hampshire notes; each complete on its own)
1. `request-nh-people-load-OPEN-1030-NOT-A-GO-20261208`. 2. **This note.** 3. `request-nh-first-scrape-OPEN-1030-NOT-A-GO-20261208`. Real order rules: manifest and people before the scrape; people and manifest independent.

## What exactly changes in `jurisdictions.yaml` (my dry run 12-08, scratch copy of ddp-open-states `origin/main` `783cc6c`, `advance-jurisdiction nh scraping --dry-run`)
Four lines, all inside the `nh:` block: `status` `probing` -> `scraping`; `enrollment.people_refresh` `false` -> `true`; `archive.enabled` `false` -> `true`; `enrollment.cloud_path` `false` -> `true`. Unchanged (it never touches them): `legbot_replica`, `embedding`, `replica_routing`, `search_refresh`, `qa_sweep`, `api_smoke_test` all false; `scrape.timeout_s` 21600 and `scrape.start_filter` false (the New Hampshire bill scraper has no `start=`, every run walks the whole session); `scrape.fargate_max_wait_s` null (the shared ceiling); `status: live`. No `openstates_scrape.timing.nh` entry is added: since SYNC-223 a `scraping` state with no timing entry is **not started by the scheduler**, only by a manual trigger, so there is no Sunday run of its own for New Hampshire.
What `scraping` does by itself: joins the weekly people refresh (it reads the host's people checkout: run the people note first), archive after each scrape, and the cloud path (Fargate collection, load into RDS).

## What must exist first: the manifest PR (ticket OPEN-1403)
`advance-jurisdiction` writes the file; the rollout takes `jurisdictions.yaml` from ddp-open-states `main`. A PR to `main` must be **merged first** (a held DRAFT like Wisconsin's #661, Tennessee's #639, Vermont's #615), merged by Review Tickets at the go. **No PR exists yet** when I write this: OPEN-1403 is being built through `/complete-ticket` (a subagent), so I will name its PR number and head in the go preparation; this note is not ready for a go until that PR exists and is reviewed. Merging is not rolling out.

## The cloud lists: no ddp-sync PR needed
As in the Wisconsin note (12-08): who the cloud owns is the manifest's `enrollment.cloud_path`; `memory_backend_jurisdictions` is gone (SYNC-157). So `cloud_path: true` IS the list change; ddp-sync reads the manifest by modification time.

## Whole-main rollout warning
`rollout-manifest.sh` takes the whole of `origin/main`. Compute, at the dry run and with the main commit the go names, `git diff <the host's current manifest commit> <that main commit> -- jurisdictions.yaml` and paste it: it must be **exactly the four New Hampshire lines and nothing else**, or stop. Held draft PRs on 12-08 that would add manifest lines if merged before the rollout: #652 (`load_on_fargate` true for every scraping and live state, it would change `nh` too), #640 (removes `enrollment.replica_routing`), #615 (Vermont), #607 (Minnesota `start_filter`), #606 (Kansas waf). Check that the host's manifest commit has not moved since your last rollout report (the Wisconsin settings rollout of 12-08 moved it).

## Part 0. Read-only reads (now; paste the lines)
* 0a. the host's `jurisdictions.yaml` commit and md5, and the `nh:` block as it is on the host (names and values, no secrets): expected `status: probing`, all enrollment flags false, `archive.enabled` false.
* 0b. anything in flight in ddp-sync (runs, archives) and when the last ddp-sync job ended.
* 0c. `openstates_scrape.timing` has no `nh` entry (grep the host's `sync_schedule.yaml` for `nh`, names only).
* 0d. the line ddp-sync logs for a `scraping` state with no timing entry (SYNC-223) for another state, so we know how it reads.

## Not authorized
Any manifest change before the PR is merged and a go names it; ddp-sync changes or restarts; `replica_routing`, `legbot_replica`, `status: live`; any other state; `archive.enabled` for any other state; any value or secret in a reply.

## What I check on the Mac side afterwards
`git diff` of the host file against the PR's file is empty for `nh`; no other state's block changed; then `reply-verified-nh-manifest-rollout`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
