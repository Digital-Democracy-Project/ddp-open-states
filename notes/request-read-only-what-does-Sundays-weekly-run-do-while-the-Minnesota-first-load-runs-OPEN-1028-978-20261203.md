# REQUEST (read-only, NOT a go): what will Sunday 12-06 02:00 UTC's weekly run do while Minnesota's first load (mn-b26c6668a54e) is still running? (OPEN-1028, OPEN-978)

**What I need from you** (plain words: reads only; nothing written, nothing started, no trigger)
1. On EC2, `ddp-sync status`: who holds the state pipeline lock for `mn` right now (owner name, run id, time left), and for `ak`, `me`, `md`.
2. ddp-sync's schedule listing (`GET /schedule`, or the log lines `openstates_scrape: registered ...`): are there jobs `openstates_scrape_mn` and `openstates_scrape_ak`, and their **next run times** (expected Sunday 12-06 02:00 UTC for both)? ddp-sync was not restarted by the rollouts, so please say whether the jobs were added by the scheduler's own re-registration or are missing.
3. How `mn-b26c6668a54e` was started (the manual trigger endpoint, or something else): a manual full run takes the pipeline lock and renews it for the whole run (code below); a run started any other way may hold no lock.
4. **What you plan** for Sunday (nothing by hand? pause a job? hold Alaska?), and whether anything else is scheduled to start at 02:00 UTC that competes (the ME and MD re-imports, other weekly states).

**Why:** Minnesota's first load will run about 3 days from 16:16 UTC 12-03, so it is still running at Sunday 12-06 02:00 UTC, which is Alaska's first scrape and every other weekly state's start. I read the ddp-sync code to give you my reading; please check it against the host.

**My reading (from ddp-sync `main` `7269fc0`, read in the dev checkout; not a test, not the host):**
* **Same state (Minnesota): refused, not doubled, not queued.** The scheduled job calls `run_state_pipeline`, which takes the state's Redis pipeline lock (SYNC-153); when it is held it raises `PipelineBusy`, which the scheduled job **logs as an error** and does nothing else; no status record, no alert of its own; the next start time tries again (APScheduler `max_instances=1`, `coalesce=True`, so no pile-up). A manual full run takes that lock and a keeper task **renews it for as long as the run lasts** (SYNC-181), so the lock should still be held on Sunday. Second guard: `cloud_collector` takes a cross-machine `SourceLock` keyed on the state, so a second launch for the same state would refuse there too (OPEN-191). Minnesota's `fargate_max_wait_s` is 259200 (72 h) and the lock TTL is derived from the waits plus load and archive retries (my arithmetic gives well over 3 days; not checked on the host).
* **Other states (Alaska, Maine, Maryland and the rest): not held back by Minnesota.** I found **no global "one cloud scrape at a time" rule in ddp-sync**: runs share a pool of 32 slots (`CLOUD_SCRAPE_SLOTS`), each state has its own lock, so Alaska's first scrape and the ME and MD re-imports start at 02:00 UTC beside Minnesota. The "no concurrent cloud scrape" rule I know is a **gate of `rollout-manifest.sh`** (it refuses while a cloud task is listed), which is why a manifest rollout cannot run during the load, not a scheduler rule. **Open question for you, not the code:** the EC2 container has 4 CPUs and the load step may run locally in ddp-sync (the manifest's `load_on_fargate` is false for most states); whether many states loading at once beside Minnesota's 3-day load is safe on that host is your judgement.
* **Edge to know:** if the lock is NOT held (item 3), Sunday's Minnesota job would start a second collection, and the `SourceLock` would be the only guard.
* **After the first load:** Minnesota has `start_filter: false` (a full walk of about 10,470 bills every weekly run, about 3 days) until it switches to incremental (OPEN-1181, a manifest PR and rollout, Ramon's go). The Sunday after the first load ends (12-13) would start another full walk unless that switch is done first.

**Gates / stop conditions:** none needed (read-only). Stop if any command would write, trigger or restart.
**Not authorized:** a trigger, a pause or resume, a lock release, a restart, a manifest rollout, any change to a job or to Minnesota's run.
**What I check on the Mac side afterwards:** your answers against my reading; then OPEN-1028 and OPEN-978 updated.
**What I did not verify:** anything on the host; whether the manual trigger holds the lock for this run; the lock TTL value; the load location for each state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
