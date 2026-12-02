# REQUEST (NOT A GO): the Minnesota manifest rollout (status `scraping`, 72 h alert age) after its prerequisite PR merges. HOLDS until my update note names the commit. 2026-12-02 (Mac side, Onboard New States; OPEN-1028, OPEN-1182)

This is a request, not a go, and I quote none. It is the manifest half of the Minnesota one-run first load: my request `e6ac5f6` (Part 2 and prerequisite A) and the Project Manager's conditional go `64ff6c8` both need Minnesota in the HOST's manifest at status `scraping` before the load can start. Nothing here scrapes, loads or archives anything.

## What I need from you
1. **Now, read-only:** Part 0 (what the host has today).
2. **Nothing else until I post an update note** that names "the merge commit of the prerequisite PR" (a short `update-` note on this branch). That PR does not exist yet: State Specific Handling is asked to build it. When the update note exists, and only under a go from Ramon in your session that names this note and that commit: Part 1 (pull first, dry run), Part 2 (the real rollout), Part 3 (the proof).

## Why (plain words), and what is and is not in the manifest today
Merged #575 (`e2a71aad`) put `mn` into the manifest at status **`probing`**, which means only probes run for it; it is **not scraped at all**, so that merge changed nothing in production. The first load needs `scraping`. I measured on a scratch copy of `origin/main` (`e2a71aad`): `advance-jurisdiction mn scraping` changes exactly four lines and nothing else:
* `status`: probing to **scraping**
* `enrollment.people_refresh`: false to **true**
* `archive.enabled`: false to **true**
* `enrollment.cloud_path`: false to **true**

(The validator refuses `scraping` unless the first three are set, so they go together.) Everything else the load needs is already in the merged entry: `scrape.fargate_max_wait_s: 259200` (the 72 h alert age; an alert age, not a stop, the 45 minute stall stop still applies), chamber names Senate and House of Representatives (OPEN-556), `scrape.votes_scraper: true`, `scrape.start_filter: false` (incremental is a later flip, its own go). The scrapers images from v117 on hold OPEN-1038 (#402), OPEN-1153 (#393) and OPEN-1181 (#410): their merges are ancestors of scrapers `2ac6a2717c` (v117) and `f9707f439` (v119), so `ddp-scrapers:119` or newer qualifies (v119 is `ddp-scrapers:121`).

## The commit this waits for
**The merge commit of the prerequisite PR (the four lines above), to be named in an update note by me.** Do not use any other commit. The rollout script fast-forwards the host to the head of `main`, so if `main` has moved past the named commit, report `git rev-parse origin/main` and read Part 1's change list against Part 1's list before going on.

## Part 0. Read-only, now
0a. The manifest commit the host has today, and whether `mn` is present on the host and at what status (expected: absent, or present at `probing` only if a rollout since 12-01 carried #575; paste the `--state mn` lines if present).
0b. `GET`/read of ddp-sync's schedule for `mn` if it exists today (expected: none).
0c. **One hazard to answer, because it decides the timing:** the manifest alone says who is scraped (every status except `probing` and `paused`). Once `mn` is `scraping` with no `timing` entry, it falls to ddp-sync's defaults: the weekly Sunday 02:00 UTC start, a full walk of 10,470 bills (about 3 days). **Say whether ddp-sync would start a scheduled Minnesota run at the next Sunday 02:00 UTC after the rollout, and what it would do with no Minnesota people in production** (ddp-sync's people check answers 409 for a state with no legislators on a manual trigger; I do not know what a scheduled run does). Report what you can read; if you cannot read it, say "cannot read".

## Part 1. Pull first, then the dry run (after my update note)
* Fast-forward your ddp-open-states checkout to the named commit (the host's validator must be the incoming one: the "pull first, then the script" rule, OPEN-532), then:
  `bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run`
  Report the exit code and the change list.
* **Expected change list for `mn`:** the four lines above (and, if this is the first rollout carrying #575, `mn` appearing as a new entry whose first view is at `scraping`). Any other state's change that is a NEW `probing` entry (no scrape runs for it) is not a stop; **any change to a `scraping` or `live` state other than `mn` is a stop**: report the lines and do not run the real rollout.

## Part 2. The real rollout (a production change: only under a go naming this note and the commit)
* `bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --state mn` (same form and gates as your earlier rollouts).
* Gates, each with its evidence line:
  * the go names this note and the commit; "now" (UTC) recorded as the restore point;
  * no cloud load or pipeline lock for any state and no ddp-sync job in the last 10 to 12 minutes; **no ddp-sync restart** (ddp-sync reads the list by modification time; the script restarts nothing);
  * **not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC; confirm in ddp-sync `main`) and not within Sunday 02:00 UTC; and, because of the hazard in 0c, do not leave Minnesota at `scraping` across a Sunday 02:00 UTC start unless the load's own gates are met (the people and image prerequisites below) or you have shown a scheduled run is harmless.** The sensible window is right before the load is triggered under its own go;
  * the image prerequisite (`ddp-scrapers:119` or newer is the latest ACTIVE revision) and Minnesota people in production (e6ac5f6 prerequisite C: 200 current legislators; **no request note for that exists yet**, so this gate will fail until one does) are the LOAD's gates (`64ff6c8`); this note repeats them only so the rollout is not done early.

## Part 3. The proof (read-only, after Part 2; paste the lines)
* The host's manifest commit equals the named commit; the validator's own line (`OK: ... jurisdiction(s) valid`); `check-jurisdiction-drift.py` and `check-core-pin-drift.py` exit codes (expected 0, all three named as in `f6da30b`).
* **The `mn` entry as the host now reads it:** `status` (scraping, NOT live), `scrape.fargate_max_wait_s` 259200, `scrape.start_filter` false, `scrape.votes_scraper` true, `enrollment.cloud_path` true, `enrollment.people_refresh` true, `archive.enabled` true, `chambers.upper` Senate and `chambers.lower` House of Representatives, and `enrollment.legbot_replica`, `embedding`, `replica_routing` all false.
* ddp-sync's own read: the alert age it would use for `mn` (expected 259200 s) and the cloud list holding `mn`; its `/schedule` unchanged for every other state.
* Then stop. **I do not ask you to trigger anything.**

## Stop conditions (stop, write nothing more, report)
Any change to a `scraping` or `live` state other than `mn`; a validator or drift check that fails; the host cannot fast-forward to the named commit; a run or pipeline lock in flight; a nightly or Sunday 02:00 UTC start inside the window; the named commit is not on `origin/main`; the dry run shows `mn` at any status other than `scraping`, or `legbot_replica`, `replica_routing` or `embedding` true.

## Rollback
The script never changes ddp-sync or the database. If the rollout must be undone before the load: roll the manifest back to the previous commit with the same script (a manifest rollout of the host's previous commit; that is Ramon's call and its own go, not yours), which returns `mn` to its earlier state. A pull that already fast-forwarded stays until then; api-v3's copy is only refreshed after the checks pass, so it keeps serving the previous list on a failure.

## Two things Ramon should know before he says "merge" (I put the same in the PR brief)
* `archive.enabled: true` comes with `scraping` (the validator forces it): ddp-sync's pipeline will run the ARCHIVE of all about 10,470 Minnesota bills right after the load. `e6ac5f6` called `archive.enabled` "a production change of its own (not authorized here)" and said to stop before archive if the go says scrape and load only. At status `scraping` that stop is not possible. Either he accepts the archive following the load, or Minnesota stays at `probing`.
* No request exists yet for Minnesota's people load (prerequisite C); without it ddp-sync's check refuses a manual trigger.

## Not authorized
Any scrape, load, archive, trigger or retry for Minnesota (the first load is the separate go `64ff6c8`, with its own conditions and Part 5 stops in `e6ac5f6`); `status: live`; `start_filter: true`; `replica_routing`; `legbot_replica`; `embedding`; any other state's manifest change; any restart or rebuild of ddp-sync; a recompute; a people load.

## What I did not verify
What the host's manifest holds today; whether a scheduled Minnesota run would start at the next Sunday 02:00 UTC or what it would do with no people (0c); whether the host's validator accepts the new entry before the pull (the dry run answers it); whether the first-load archive step has a size limit; the exact merge commit (the PR is not built yet).

Tickets: OPEN-1028, OPEN-1182, OPEN-1099, OPEN-1181; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
