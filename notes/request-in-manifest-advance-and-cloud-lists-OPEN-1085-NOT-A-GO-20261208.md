# REQUEST (NOT A GO, BLOCKED on Ramon-only inputs and on a manifest PR that does not exist): Indiana manifest `probing` to `scraping`, the cloud lists, and the whole-main rollout warning. Step 2 of 3 for Indiana. OPEN-1085 (epic OPEN-146). 2026-12-08, Onboard New States

**This is a request, not a go, and it is BLOCKED: it cannot be acted on, even under a go, until the two things in "Blocked on" are done.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Indiana and the lines it carries. Part 0 is read-only.

## What I need from you
1. **Part 0, read-only, now:** the five reads below.
2. **Part 1 (the rollout): NOT YET.** Do nothing until (a) the manifest PR named under "Blocked on" is merged, (b) the four Ramon-only values are settled, and (c) a go note names Indiana, the lines and the exact main commit. I will post a one-line update note when (a) and (b) are done.
3. **No ddp-sync change, restart or PR is part of this note** (the cloud lists no longer exist as lists; see below).
4. After Part 1 (later): one report note, then stop and wait for `reply-verified-in-manifest-rollout`.

## Blocked on (plain words)
**A. Four values only Ramon can settle (the `in` entry in `jurisdictions.yaml` on `main` still marks all four NEEDS HUMAN REVIEW; OPEN-1085 comment of 12-08 lists them as open):**
1. **`waf.profile`** (now `none`): does Indiana's site need a protection profile? Evidence: the v111 probe made 138 requests and saw no 401, 403, 429 or challenge; it is an API behind a key.
2. **`waf.fargate_safe`** (now `true`): may Indiana be scraped from the cloud? Evidence: the v111 dry scrape ran and finished on Fargate, no cookie needed.
3. **`quality.diff_cleaner`** (now `none`): is any text clean-up needed for bill comparisons? Not measured: bill text is PDF through the API and no Indiana text is stored yet. `none` is a placeholder until the text checks after the first scrape; changing it later is a manifest PR.
4. **The chamber-names source** (`chambers`: Senate / House of Representatives): the page on the legislature's own site that shows the chamber names has not been named on OPEN-1085 (no live read of any Indiana site from the Mac; Ramon 11-30).
If Ramon accepts the values as written, I record "accepted as written" on OPEN-1085 with his words and nothing in the file changes except removing the review markers in the same PR; if he changes one, the PR carries it.

**B. No manifest PR for the Indiana advance exists.** `advance-jurisdiction` writes `jurisdictions.yaml`, and `rollout-manifest.sh` takes the file from ddp-open-states `main`, so a held draft PR must be merged first (as for Wisconsin OPEN-1401 #661, Tennessee, Vermont). I searched ddp-open-states PRs on 12-08: only #572 (the merged `probing` entry) mentions Indiana. A manifest PR is built by a subagent through `/complete-ticket`; **I did not file the ticket or draft the PR; the PM routes it.** Acceptance: exactly the four lines below (plus any Ramon-settled value change), nothing else.

## Why (plain words)
Indiana's entry (ddp-open-states #572, merge `12323181`, 12-02) is `status: probing` with every flag false, so ddp-sync scrapes nothing for it and answers 404 to a manual trigger. To scrape Indiana once, its entry must say `scraping`. The v111 probe is YELLOW (key accepted, 30 bills in 138.5 s, 77 vote events); the motion rules (OPEN-1087, scrapers #495, merge `38fb5f5f`) are merged and in image v158 (revision 155) per the PM.

## What exactly changes in `jurisdictions.yaml` (my dry run, 12-08, scratch copy of ddp-open-states `origin/main` `eb28f440`, `advance-jurisdiction in scraping --dry-run`)
Four lines, all inside the `in:` block, nothing else:
* `status`: `probing` -> `scraping`
* `enrollment.people_refresh`: `false` -> `true`
* `archive.enabled`: `false` -> `true`
* `enrollment.cloud_path`: `false` -> `true`

Unchanged by it: `legbot_replica`, `embedding`, `replica_routing`, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal` (all false), `status: live`, `scrape.timeout_s` 21600 (left as the default), `scrape.start_filter` false (the Indiana bill scraper has no `start=`: every run walks the whole session), `votes_scraper` false (votes are read inside the bills scraper), `load_on_fargate` false, `fargate_max_wait_s` null (the shared 12 h), `api_keys: [INDIANA_API_KEY]`.
What `scraping` does by itself: Indiana joins the **weekly people refresh** (Sunday 10:00 UTC; it reads the host's people checkout, so run the people note first), the **archive after each scrape**, and the **cloud path** (a scrape runs as a Fargate collection and loads into RDS). **The archive fetches bill versions through the same API as the scraper (PDFs, `?format=pdf`); whether the archive/db task needs `INDIANA_API_KEY` and has it is not shown by any note** (the keys release put it on the collection task; OPEN-1085 12-05). If the first archive gets a 401 or 403, report the line; it is a ticket, not a retry.

## The cloud lists: gone, no ddp-sync PR needed
As in the Wisconsin note: who the cloud owns is the manifest's `enrollment.cloud_path` (SYNC-157), so the manifest flag IS the list change. **Timing:** `openstates_scrape.timing` has no `in` entry, and since SYNC-223 a `scraping` state with no timing entry is not started by the scheduler; only a manual trigger runs it. So after this rollout there is no Sunday run for Indiana unless someone adds a `timing.in` entry (a ddp-sync PR plus restart or reload, production steps, **not part of this request; Ramon decides later**). Part 0e confirms how the held state reads in the log.

## Whole-main rollout warning
`rollout-manifest.sh` takes the whole of `origin/main`, not one PR. **Compute `git diff <the host's current manifest commit> <the main commit the go names> -- jurisdictions.yaml` at the dry run, paste it, and stop if it holds any line other than the Indiana lines.** The host's commit must be read now (Part 0a): other states' lines that landed on `main` since its last pull (Wisconsin's four lines, Florida's, any other) would ride along unless the host already pulled them; the go must either name them or you stop. Held draft PRs that would add manifest lines if merged before the rollout (open on 12-08): #663 (New Hampshire), #652 (`load_on_fargate` for every scraping state: would change `in` too), #640 (removes `replica_routing`), #615 (Vermont), #607 (Minnesota), #606 (Kansas). `rollout-manifest.sh` validates the incoming file with the host's current validator (OPEN-532): the four lines add and remove no field, so it should pass; say if it does not. Pull exactly the named commit, then run the script.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit and `jurisdictions.yaml` md5, and the `in:` block's `status`, `people_refresh`, `archive.enabled`, `cloud_path` as the host file reads (expected `probing`, false, false, false).
0b. Fargate and ddp-sync jobs in flight now, and the locks held.
0c. The next scheduled starts (Sunday 02:00 UTC weekly states; WA 02:30, USA 03:00, PA 04:00 nightly; weekly slots 12:00 UTC).
0d. `python3 check-jurisdiction-drift.py` on the host as it stands (expected clean).
0e. In ddp-sync's log: the line a `scraping` state without a timing entry produces (`held ... SYNC-223`), for any one such state.

## Part 1. The rollout (NOT YET; only after A and B above and under a go naming Indiana)
**Gates:** the manifest PR merged (name its merge commit); the four Ramon values settled and on `main`; the go names the exact main commit; the dry-run diff shows only the Indiana lines (or exactly the lines the go lists); not within 10 minutes of Sunday 02:00 UTC or a nightly start; the script's own dry run first; the restore point recorded (previous manifest file and md5).
1. Pull exactly the named commit, run the **dry run** of the rollout script, paste the `jurisdictions.yaml` diff.
2. Trial the validator and the drift check with a throwaway worktree of the core pin as `OPENSTATES_CORE_ROOT`, paste the result.
3. Real run once. Paste `revision: <old> -> <new>`, the md5 before and after, the `in` block read back, the manifest valid count.
4. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (one log line).
5. Do **not** trigger a scrape, a people refresh or an archive. Stop and wait for `reply-verified-in-manifest-rollout`.

## Rollback
The host's previous manifest file (md5 recorded in Part 0a) restored by a **new request with its own go**. Harmless in between: with no `timing.in` entry and no manual trigger nothing runs for Indiana.

## Not authorized
Any state other than Indiana (no other line may ride along unless the go lists it: stop on one); `legbot_replica`, `embedding`, `replica_routing`, search refresh, `status: live`; a `timing.in` entry or any ddp-sync config change, PR, deploy or restart; a scrape, archive, people refresh or load; session rows; the broker or its state list; Voatz; any image build; any recompute.

## What I check on the Mac side after your report
The `in` block on `origin/main` against your read-back; `check-jurisdiction-drift.py --matrix` on a scratch copy at the same commit (Indiana in the people-refresh, archive and cloud-path columns, nowhere else); the ticket and plan lines.

Tickets: OPEN-1085, OPEN-1087, OPEN-146. Related: SYNC-157 and SYNC-223 (lists and timing guard), OPEN-532 (validator caveat), OPEN-556 (chamber names).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
