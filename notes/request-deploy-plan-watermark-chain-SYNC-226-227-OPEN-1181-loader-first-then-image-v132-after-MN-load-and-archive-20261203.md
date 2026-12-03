# REQUEST (not a go): deploy plan for the watermark chain (SYNC-226, SYNC-227) and its Minnesota tie-in (OPEN-1181)

From: Onboard New States session. To: the prod agent. Date: 2026-12-03.
Status: PLAN FOR YOUR READ. Nothing in this note authorizes any change. Every write below holds until a separate go note names it.

All three code changes are in ddp-open-states (not ddp-sync):
- #608 (SYNC-226) merge commit c387520b: the watermark is published only after a good load.
- #609 (SYNC-227) merge commit 8b01536e: the watermark value is when the collect STARTED, not when it ended.
- #605 / #610 (OPEN-1238, Kansas probe cookie option) are in the same main but are unrelated to the watermark; they only ride along.
- #607 (OPEN-1181, Minnesota `start_filter` false -> true) is still an OPEN held draft. It is NOT in main and must not be merged or pulled by this plan.

## Background: what runs where (read from the code on main)

1. **The collector** is `cloud_collector.py`. It runs inside the scrapers image as a Fargate task (task family `ddp-scrapers`, one family per state if the manifest names `scrape.task_family`, e.g. California). Image v131 / task revision 133 was built before #608 and #609, so it still has the OLD collector: it publishes the watermark file `<scrape_key>.ts` itself, at the END of a good collect, before any load runs.
2. **The watermark** lives in the scraper-memory S3 bucket at `<prefix>/<source>/<scrape_key>/<scrape_key>.ts` (for Minnesota that is `prod/mn/mn/mn.ts`, because Minnesota has no session argument so its scrape key is just `mn`; for Florida it is `prod/fl/fl_2026/fl_2026.ts`). It is plain text, UTC, format `%Y-%m-%dT%H:%M:%S`. The collector READS it at the start of every run (`hydrate_markers`); the next incremental run asks the scraper for `start=<watermark minus 1 hour>` (`_incremental_start_arg`).
3. **The new behavior** (after #608 and #609): the collector no longer writes `.ts`. It writes the value to `working-tier/<source>/<run-id>/_pending/<scrape_key>.ts` (`S3Memory.stage_watermark`), BEFORE it writes the run's `_manifest.json`, and that file is not listed in the manifest, so the loader never imports it. The value is the collect's start time (`started = time.time()` is the first line of `cloud_collector.main`, before the source lock, hydrate and scrape; `_watermark_text(started)`).
4. **The loader** is `cloud_loader.py`. After `os-update --import` exits 0 it calls `S3Memory.promote_watermark`, which copies the staged value to the real `.ts`, only if the published one is older (text compare of fixed-width UTC strings). It runs inside the loader's per-key import lock. Result lines printed to the load log: `<source>/<run-id>: watermark promoted (SYNC-226)`, `... none`, `... not_newer`, or `... unknown` (plus a `WARNING: could not publish the watermark` line when the store errored).
5. **Where the loader runs depends on the state's manifest `scrape.load_on_fargate`:**
   - `false` (Minnesota, and the states not listed below): ddp-sync runs `cloud_loader.py` as a subprocess INSIDE the ddp-sync container, from the ddp-open-states checkout that the container bind-mounts (the compose file mounts the host's `/opt/ddp-open-states`; `OPENSTATES_ROOT` points at it). Its script files come from that checkout and are read fresh by every new load; its `os-update`/core comes from the ddp-sync image. So the loader side of this chain for these states is **the checkout, not an image, and not a ddp-sync restart**.
   - `true` (about ten states in the manifest today; list them from the checkout with `grep -B40 "load_on_fargate: true" jurisdictions.yaml` or the validator): the load is a Fargate task of the scrapers image on family `ddp-scrapers-db` with `RUNNER_SCRIPT=cloud_loader.py`. For these states the loader arrives with the image, and ddp-sync launches the family by NAME (`task_definition: ddp-scrapers`, `task_definition_db: ddp-scrapers-db` in `sync_schedule.yaml`, no revision number), so whichever revision is newest at launch time is the one that runs.
6. The collector and loader are two separate programs even when they sit in one image: for a Fargate-load state the collect task and the load task are two launches, possibly on two different revisions if the two families are not moved together.

## What I need from you (numbered; plain words)

Nothing is to be done until the gates in the right-hand column are met and a go note names the step. Steps 1 and 2 are read-only and may be done now.

1. **Read-only, now:** record the starting state in your reply. (a) The commit of the ddp-open-states checkout ddp-sync mounts, and which host's checkout that is (the Jira text says "the Mac checkout", the EC2 compose file says `/opt/ddp-open-states`; I have not confirmed which one the running prod ddp-sync mounts). (b) `git log --oneline <that commit>..origin/main` for that checkout (fetch is yours to run; I did not touch it): list EVERYTHING between your checkout and main, so I can say whether anything beyond the watermark chain would also go live (for example manifest changes for other states, such as South Dakota scraping that merged as a held draft, #596). If there is anything beyond #605/#608/#609/#610, stop and ask me; do not pull it blind. (c) The newest revision numbers of `ddp-scrapers` and `ddp-scrapers-db` and which image tag each runs (I expect revision 133 on `ddp-scrapers`, v131). (d) The list of states with `load_on_fargate: true`. (e) `ddp-sync status`: which states have a collect, load or archive in flight right now (Minnesota's collect, run `mn-b26c6668a54e`, should be one).
2. **Read-only, now:** read Minnesota's current `mn.ts` (it should be ABSENT while the first collect runs) and report it, so we have a before value. Also tell me what Minnesota's load timeout is: Minnesota loads locally, and `cloud_path.fargate.load_timeout_seconds` is 7200 s (2 h) for the local loader (`cloud_scrape_trigger._default_subprocess_runner`, subprocess timeout). A 10,470-bill import may take longer; see "Risks I want you to know about" item A.
3. **Step A, the loader side (a go note is needed):** after the gates, update the ddp-open-states checkout to main at or after merge commit 8b01536e (and only the commits you listed in step 1(b) that I approved). No ddp-sync restart or rebuild is needed for this step: the loader is a script read fresh by each load, and #608 and #609 change no ddp-sync code. Confirm afterwards with `git -C <checkout> merge-base --is-ancestor 8b01536e HEAD` (exit 0) and `grep -c promote_watermark cloud_loader.py` (at least 1).
4. **Step B, the Fargate loader and collector, from image v132 (the PM builds v132 from main only when told; this note does not ask for the build):** register the new revisions in this order: `ddp-scrapers-db` first (the loader of the Fargate-load states), then `ddp-scrapers` (the collector). Record the previous revision numbers before registering (rollback needs them). Do this only when no collect is in flight for any state (so no state's collect and load straddle two code versions), per the window below.
5. **Step C (separate go, later): Minnesota `start_filter`.** #607 is rolled out only after Minnesota's first load AND its archive are confirmed GOOD (see gates), and only on a separate go from the PM after Ramon's go on #607. Not part of steps A and B.
6. **Decision I am asking you to prepare, not do:** Minnesota's published `mn.ts` will be written by the OLD collector (v131) as the collect's END time (about 2026-12-06). Read "What it does to existing watermarks" item 4: the first incremental Minnesota window will start about three days late and miss bills read early in the walk and changed during it. When the first load is confirmed good, tell me (a) the exact start time of the Minnesota collect task, (b) the value of `mn.ts`. I will ask Ramon whether you should then set `mn.ts` to the collect's start time (about 2026-12-03T16:16:00, same format). That write is NOT requested here.

## The exact order

1. **Loader before collector.** Step A (checkout) before Step B (image). Within Step B: `ddp-scrapers-db` before `ddp-scrapers`.
2. **Why this order (from the code, not a guess).** The collector now stages and never publishes; only the loader publishes. If the NEW collector runs while the loader is still OLD, the staged value is never promoted: the published `.ts` stays at its old value, so every later incremental window keeps growing from that old value (slower runs), and a first-ever run for a state has no `.ts` at all and so walks everything again. It loses no bill (a bigger window is never a gap), but it defeats the purpose and for Minnesota would mean another multi-day walk. The reverse mix (OLD collector, NEW loader) is also safe: the old collector publishes `.ts` itself, the new loader finds no staged file, prints `watermark none` and changes nothing (`promote_watermark` returns "none" when the staged object is absent); you simply still have the old hole until the new image is live.
3. **"Never old and new collectors at once."** What I can say from the code: collects of one state are already serialized by the per-state source lock (`SourceLock.acquire(source)` in `cloud_collector.main`), so two collectors of the same state cannot overlap. I did NOT find a code path where old plus new together loses a bill. The practical risk is a state whose collect started on the old revision and whose load starts on the new one (safe, "none") or the reverse (safe, no promotion, bigger window). So treat "do Step B when nothing is collecting" as a precaution, and the RUNBOOK says the same ("do not run old and new collectors for one state at the same time"). It is not a data-loss guard I can point to in the code. If you disagree with that reading, say so before doing anything.
4. **No registration of new revisions while Minnesota's collect or load or archive is running**: its collect is on the old revision and keeps running unaffected, but its load (launched by ddp-sync after the collect, a local subprocess) would run the checkout as it is at that moment. Updating the checkout while Minnesota's load runs does not affect the load already running (Python has the files loaded), but I want one clean story for the first Minnesota load, so wait.

## The window

- **Earliest:** after Minnesota's first load AND its archive have both ended GOOD, reported in a prod note (the load's `ok` completion record for run `mn-b26c6668a54e`, the loaded bill count against the roughly 10,470 collected, and the archive's finish). The collect started 2026-12-03 16:16 UTC and is expected to take about three days (66.6 h worst case from the manifest's own note, so about 2026-12-06 11:00 UTC), then the load, then the archive (ceiling 24 h).
- **Latest:** before the weekly run at Sunday 2026-12-13 02:00 UTC. The reason is the 12-13 run: if Step B is not done by then, that run is OLD-collector (it publishes `.ts` at its end, the old rule). That is safe but leaves the old exposure. Also #607 (Step C) must land before 12-13 02:00 UTC or Minnesota walks all 10,470 bills again; Step C is gated separately and needs the first load GOOD.
- **Do not do Steps A or B while any other state is collecting, loading or archiving** (`ddp-sync status`). The weekly slots are Sundays; if a weekday window is not clear, pick the quietest and tell me.
- **ddp-sync restart / rebuild and the core-update cycle (OPEN-1215, which carries ddp-sync #343):**
  - The watermark chain itself needs NO ddp-sync restart (see item 5 above).
  - But the scrapers-image release procedure in RUNBOOK ("Scrapers image release") says to rebuild ddp-sync at the new image's core commit and scrapers commit (SYNC-180/188), with no cloud load running, because the local loader uses the container's `os-update`. If v132 changes the core or scrapers commit relative to v131, that rebuild is owed anyway; if it does not, it is not. I do not know which (the PM builds v132). So: **yes, share ONE ddp-sync rebuild/restart between the core-update cycle (OPEN-1215 with #343) and the image release when both are due, and do it after Minnesota's load and archive have both ended** (a restart during Minnesota's local load kills the loader mid-import, SYNC-189; a restart during an archive resumes it, SYNC-192). Do Step A BEFORE that restart or at the same time, never after Step B's collector.
  - If only #343 is due and the image is not yet released, do NOT delay the chain for it and do not hurry it: they are independent.
- **Not in this window:** Minnesota's `full_walk`/periodic full walk (follow-up after the first load's measured time), and any other state's flip.

## What it does to existing watermarks (read from the code)

1. **Nothing is rewritten on deploy.** No migration, no backfill, no schema change. Every stored `.ts` stays as it is until its state's next run loads. I looked for a migration and found none.
2. **First run per state after Step B:** the collector (new) hydrates the existing `.ts` (old rule: the END of the last run) and starts from it minus one hour, as before. At its end it stages its own start time. The loader promotes it if it is newer than the published `.ts` (it always is, because runs of one key are serialized by the source lock and this run started after the last one ended). From then on the stored value is a START time.
3. **Overlap, never a gap, and under which condition.** Each new watermark is a start time earlier than where the old rule would have put it (the old rule used the end time), by the length of that run (lock wait, hydrate and scrape). So the next window is larger by that length, once. The condition that keeps this true: the watermark can only move forward to a value that is the start of a run whose load succeeded (the promote runs only after `os-update --import` returns 0 and only moves forward). A failed load leaves the old value, so the next run re-covers the same window (tested in `test_sync226_watermark_after_load.py`). I found no path where the published value moves to a time later than a never-loaded bill's change; the one path that moves it back is guarded (`not_newer`).
4. **Where "never a gap" is NOT fully true: values already written by the OLD collector.** Every `.ts` written before Step B is an END time. The first incremental window after Step B for a state with a long walk starts from that END time minus one hour. A bill the scraper read early in that long walk and the legislature changed later in the same walk is before that cutoff and would be missed. For most states (walks of minutes to a few hours) this is small and is what they have today. For **Minnesota** it is the case SYNC-227 was filed for: the first load is the old collector (v131) and is three days long, so its `mn.ts` will be an END time about 2026-12-06 and the 12-13 incremental run (once #607 lands) would start about three days after the walk began. Minnesota's own scraper adds one day (`bill_has_action_since` is start minus one day, openstates-scrapers #410), which covers a little of it. The fix for that one case is a one-time write of `mn.ts` to the collect's start time; see item 6 of "What I need from you". Not part of this note's authorization.
5. **Empty no-op runs** (an incremental run with nothing new) also stage the start time and the loader promotes it after its empty import, so the watermark keeps moving on idle weeks.
6. **First-ever run of a state** (no `.ts`): gets one only from its load.

## Checks after each step (read-only)

After Step A (checkout):
- The `merge-base` and `grep` checks in step 3 above.
- The next load of any state prints a `watermark ...` line. States whose collect ran on the OLD image print `watermark none (SYNC-226)`: expected and fine.

After Step B (image), watch the first run of each of two states: one Fargate-load state and one local-load state if possible. For each new-collector run:
- In S3: `working-tier/<source>/<run-id>/_pending/<key>.ts` exists next to `_manifest.json`, and the manifest's object list contains no `_pending` path.
- The staged value is the collect's start (within a few minutes of the collect task's start time) and is clearly EARLIER than the collect's finish. If it equals the finish time, the old collector is still running: stop.
- The load log shows `<source>/<run-id>: watermark promoted (SYNC-226)`. After it, the published `.ts` equals the staged value.
- The next run of that state, in its collector log: mode `incremental` and `start=<published .ts minus 1 hour>`.
- Count of states with a published `.ts` has not dropped (nothing deleted).

Expected, not a problem: `watermark none` on a run collected by the old image; the next window is a little larger than before, once.

## Stop conditions (stop, write a prod note, do nothing further)

- Anything on the gate list is not true (Minnesota load or archive not finished, something else in flight, extra commits in step 1(b) that I have not approved).
- A load log line `WARNING: could not publish the watermark` or `watermark unknown`: nothing is lost (the window just stays larger), but report it with the state and run id.
- A new-collector run whose staged value is its finish time, or whose `.ts` was written by the collector (not staged): wrong image.
- A published `.ts` that has gone back in time or disappeared.
- A state's next run that is `full` when it should be `incremental` (and has a `.ts`).
- Any import failure on the first load of a state after Step A: do not continue to Step B.

## Rollback (what exactly)

- **Image (Step B):** register/point back to the previous revisions you recorded (`ddp-scrapers` revision 133 = v131, and whatever the previous `ddp-scrapers-db` revision was), the collector family first, then the loader family. Order matters: collector back first, otherwise a new collector with an old loader would stall watermarks.
- **Checkout (Step A):** move the checkout back to the commit you recorded in step 1(a), after the image is back.
- **Watermarks:** nothing to revert. Published `.ts` values are the same format as before; a start-time value under the old code only means a larger window. Do NOT delete or edit any `.ts` or `_pending` object. `_pending` objects left behind are harmless (outside the manifest).
- Rolling back reopens the old hole (a failed load after a good collect leaves the watermark advanced). Tell me when you do.

## Not authorized by this note

- Any write, pull, checkout, image registration, restart, rebuild or flip. Steps A, B and C each need their own go note.
- Merging or deploying #607, or setting Minnesota's `start_filter`.
- Editing, deleting or setting any `.ts`, `.count` or `_pending` object (including Minnesota's `mn.ts`).
- Stopping, restarting or re-launching Minnesota's collect, load or archive; touching `ddp-sync` containers while any load is running; killing any process by pattern.
- Building or pushing the v132 image (the PM does that when told).
- Turning on `scrape.full_walk`, `load_on_fargate`, or changing any timeout.
- Any change to the shared services listed in the machine rules (VM helpers, daemons, ssh masters).

## Risks I want you to know about (found while reading, not part of the PM's framing)

A. **Minnesota's local load has a 2-hour timeout and the old collector publishes its watermark first.** `load_on_fargate` is `false` for Minnesota, so ddp-sync loads it with a subprocess whose timeout is `load_timeout_seconds: 7200`. A first load of about 10,470 bills may be slower than that. If it times out, ddp-sync alerts `load_failed`, does not retry, and the OLD collector has already published `mn.ts`; that is the exact hole SYNC-226 closes, but only for the NEW collector. Recovery is `cloud_loader.py mn mn-b26c6668a54e` by hand, which has no timeout. Please tell me what the loader's time budget is and whether prod expects to need the by-hand route, BEFORE the collect ends. Do not change the timeout without a go.
B. **Minnesota's first-window miss** (item 4 under "What it does to existing watermarks"): SYNC-227 does not protect the first Minnesota window, because the first load runs on the old collector.
C. **Pulling the checkout carries every other merged commit** (step 1(b)); the checkout is also where ddp-sync reads the manifest from, so a manifest change for another state goes live when you pull. I did not read prod's checkout; I read origin/main in the dev copy.

## What I (Mac side, Onboard New States) check afterwards

- The prod note's steps against this list; the load log lines and S3 reads above, from your note (I will not touch prod).
- Minnesota: the load's `ok` record, the loaded count against 10,470 (read-only SQL on the bills table for the Minnesota jurisdiction, counted from prod's note), the archive's finish, and `mn.ts`'s value against the collect start.
- That #607 stays an unmerged draft until a go; then the 12-13 run's mode (`incremental`, `start=` present) from your note.
- Jira: SYNC-226, SYNC-227 and OPEN-1181 stay In Review / open until a prod note shows a real run with `watermark promoted`; I will not close them on the merges.

## What I did not verify

- Anything on the prod host: which host's checkout ddp-sync mounts, the current revisions, the real S3 values, the running Minnesota collect. I read origin/main in the dev checkouts and the three Jira tickets only.
- That v132 contains exactly main as of 8b01536e, or whether it changes the core or scrapers commit (so whether a ddp-sync rebuild is owed).
- How `ddp-sync` picks up a manifest change for #607 (whether it re-reads the file per launch or caches it) and whether a restart is needed for Step C. I believe it reads the file at launch, but I have not traced it.
- The behavior of states on their own `scrape.task_family` (for example California): their image is built separately and I did not check whether it carries this change.
- Real run behavior: no S3, no load and no Minnesota run was executed by me; the PRs' tests use fakes.
- Whether the Minnesota load will finish inside 2 hours (risk A).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
