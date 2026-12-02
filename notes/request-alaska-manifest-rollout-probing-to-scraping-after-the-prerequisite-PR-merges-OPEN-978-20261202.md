# REQUEST (NOT A GO, HOLDS until my update note): the manifest rollout that moves Alaska from probing to scraping, after its prerequisite PR merges. 2026-12-02 (Mac side, Onboard New States; OPEN-978)

This is a request, not a go, and I quote none. The Project Manager session writes the go and quotes Ramon (his pop-up answer of 12-02 was "Create sessions and switch on scraping (Recommended)"). **Nothing here runs until (a) the prerequisite PR below is merged and I post an update note naming its merge commit, and (b) a go in your session names this file and that commit.** A state at `probing` is not scraped at all (only probes run); the rollout is what makes Alaska scraped.

## What I need from you
1. **Now, read-only:** Part 0.
2. **After my update note and a go naming this file:** Part 1 (dry run, report), then Part 2 (the real rollout), then Part 3 (checks).
3. **Not in this note:** the first scrape (its own request and go), the session rows (my broker note `request-alaska-session-rows-dry-run-then-create-OPEN-978-20261202.md`, which holds until Alaska has sessions), any LegBot or routing step.

## Why (plain words)
Alaska's votes now name voters (309 of 327 events on the 100-bill v111 probe), motion rules and the session-end fix are merged, and its people are loaded on production (your note `d5e3846`). Ramon decided to switch Alaska's scraping on. The manifest on `origin/main` (`e2a71aa`, 12-02) still has Alaska at `status: probing` with every flag false and `scrape.start_filter: false`. Alaska accepts `start=` since scrapers #414 (OPEN-1188), so the flip also sets `start_filter: true`.

## The prerequisite (what I wait for)
One manifest-only pull request for Alaska, built by State Specific Handling through `/complete-ticket` and merged by Review Tickets. By the validator and `advance-jurisdiction` code it must change **only the `ak:` block**: `status: scraping`; `enrollment.people_refresh: true`, `archive.enabled: true`, `enrollment.cloud_path: true` (what `advance-jurisdiction ak scraping` sets); `scrape.start_filter: true`. `legbot_replica`, `embedding`, `replica_routing`, `search_refresh`, `qa_sweep`, `api_smoke_test`, `broker_bill_event_signal`, `waf`, `diff_cleaner` stay as they are (false, none). I name its merge commit in an update note; **do not roll out anything else on this note**.

## Part 0. Read-only, now
* The host's current manifest revision and Alaska's entry as it stands (print `status`, `scrape.start_filter`, `archive.enabled`, enrollment flags): expected `probing`, `false`, `false`, all false.
* What ddp-sync's schedule would do for a state that is `scraping` but has never been scraped: it has no `openstates_scrape.timing` entry for `ak` (my reading, not verified: it falls to the weekly default, Sunday 02:00 UTC). **Say plainly what the Sunday 2026-12-06 02:00 UTC run would scrape for Alaska** (which sessions: the scraper lists the 28th to 34th Legislature, 7 sessions, about 857 bills in the 34th alone; the first-scrape time is not measured and `timeout_s` is 21,600 s). This decides when the rollout may land.
* ECS: nothing in flight for Alaska; the other pending gos (Montana rescrape, Oklahoma retry, Minnesota first load, Virginia relabel, Kentucky and Idaho steps) and when each runs, so the rollout does not overlap another manifest change.

## Part 1. Dry run (read-only; after my update note)
`bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root <path> --dry-run --state ak` (and the Mac host is Ramon's, not yours). **Pull first, then the script** (it validates the incoming file with the host's current validator, OPEN-532): fast-forward the checkout to the commit I name, then dry-run. Report the exit code and the change list, and read it against this one: **Alaska only: `status` probing to scraping; `people_refresh`, `archive.enabled`, `cloud_path` false to true; `start_filter` false to true; nothing else for any state.** Any other difference (another state, another Alaska key): stop and report; do not run Part 2.

## Part 2. The real rollout (a production change: only under a go naming this note and the commit)
**Gates:** the commit I name equals the checkout's `HEAD` after the pull; nothing in flight (no cloud load, no pipeline lock, no ddp-sync job in the last 10 to 12 minutes, no ddp-sync restart); **not within the 6 hours before Sunday 02:00 UTC** unless Part 0 says the Sunday run for Alaska is acceptable to Ramon (a state at `scraping` is scraped by the weekly run); not at a nightly start (WA 02:30, USA 03:00, PA 04:00); record "now" (UTC) as the restore point. Run the script as in your earlier rollouts (`cd87203` shape; the script stops at its first failed gate or check). **No ddp-sync restart** unless the drift check says its own lists changed, and then only on a person's word.

## Part 3. Proof and checks (read-only, after Part 2; paste the lines)
* The host's checkout `HEAD` equals the commit I named; `ak` printed from the host's manifest: `status: scraping`, `people_refresh: true`, `archive.enabled: true`, `cloud_path: true`, `start_filter: true`, `legbot_replica: false`, `replica_routing: false`, `embedding: false`.
* api-v3's copy of the list (`/ddp/enrollment`) shows Alaska `scraping` with the same flags (the script prints it).
* `check-jurisdiction-drift.py` and `check-core-pin-drift.py` exit 0 (all three named).
* ddp-sync's read of the list: `ak status scraping` (state it, with the time); `/schedule` shows the next Alaska run and its time (UTC) and whether it is the Sunday run.
* Mac side (mine, after your note): Alaska persons, sessions and bills on the replica (still 0 sessions, 0 bills until the first scrape), and the ticket lines.

## Stop conditions (stop, report, do not retry)
Any difference in Part 1's change list from the list above; a gate not met; the script exits non-zero; the validator refuses the incoming list; a drift check non-zero; api-v3's copy not showing Alaska `scraping`; an Alaska scrape starts before a go for it.

## Rollback
The script never restarts anything and a fast-forward pull is not undone. To roll back, a revert of the Alaska block is merged on `main` and rolled out the same way (a new PR and a new go; Ramon's call, not yours). This step writes nothing to the database, so the restore point recorded in Part 2 is only a marker. Until a scrape runs, Alaska at `scraping` changes no stored data.

## Not authorized
Any scrape, re-scrape, load or probe of Alaska; a recompute or relabel; the session rows (broker note, held); `replica_routing`; `legbot_replica`; `embedding` or any search flag; `status: live`; any other state's manifest change; any ddp-sync restart or rebuild; any change to Alaska's timing in ddp-sync; any broker write.

## What I did not verify
That the prerequisite PR exists or is merged (nothing built when I wrote this); the Sunday run's scope and duration for a never-scraped state; the first-scrape time against the 6 h limit; that ddp-sync would not scrape Alaska the moment it reads the new list; production's manifest revision (from notes, not read).

Tickets: OPEN-978, OPEN-1188, OPEN-1167; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
