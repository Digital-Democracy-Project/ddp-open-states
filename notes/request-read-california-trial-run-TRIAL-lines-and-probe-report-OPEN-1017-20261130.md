# REQUEST (read-only, NOT a go for you): please read the California Fargate trial's `TRIAL` log lines and its probe report after the run has finished. 2026-11-30 (Mac side, Research Questions; OPEN-1017)

**Ramon's go (2026-11-30, his words): "go for the live run".** The go is for **him to push, register and launch the trial from the Mac himself**, as he did for the New Hampshire probe. **It is not a go for you to launch, register or push anything.** This note is read-only for you.

## What happens on the Mac (Ramon; I do not run these)
1. `bash ~/Developer/repos/ddp-open-states/deploy-california-trial.sh` pushes the image `ddp-scrapers:ca-trial-1` (built and checked on the test Docker VM, 11-30) and registers a NEW task-definition family **`ddp-scrapers-ca-trial`** (2 vCPU, 8 GiB, 50 GiB temporary disk; no database login on any container). `ddp-scrapers` and `ddp-scrapers-db` are not changed.
2. One probe run on that family (RUNBOOK.md, "California on Fargate: the timed trial"): `RUNNER_SCRIPT=verify-jurisdiction`, command `ca --fargate --sample-bills 50 --max-objects 500`, `RUN_ID=ca-trial-1`, `MEMORY_PREFIX=dev-ca-trial`. The California image's own entrypoint starts MariaDB inside the task, makes **one HEAD request** and downloads the Legislature's **~1.1 GB** daily file plus the 15 KB loader kit, loads it, then runs the probe. Cost: roughly a dollar or less (not measured).

## What I need from you, after the task has stopped (Ramon or the PM will say when; do not read a task that is still running)
1. **The task's log lines that start with `TRIAL `**, quoted exactly: database start seconds; the downloads server's answer to the HEAD request (status line, and any redirect, 403, 429 or timeout); download seconds and size; load seconds; disk used and free; peak memory (bytes); scrape seconds and exit code; total seconds. Also the task's end state (stopped reason, exit code, the failing step if a `TRIAL failed step=...` line is printed).
2. **`report.md` and `result.json` under `dev-ca-trial`** (output folder `probe/ca/probe-ca-ca-trial-1` or whatever the probe printed): the classification (GREEN/YELLOW/RED), wall clock, the sample header line (`sample: N bill(s) and M vote event(s)`), the session spelling and `active_sessions`, and per gate A to J: PASS, WARN, FAIL or SKIP with a one-line reason for each non-PASS.
3. The task's **total wall clock** (start and stop, UTC) and, if you can read it without ECS access, the task's CPU and memory size as registered. If you cannot read ECS, say so; do not guess.
4. Nothing else.

## Not authorized
Any launch, retry, push, register, deregister or other ECS or ECR change; any write to a working tier, the database, the broker or the manifest; opening anything outside the `dev-ca-trial` prefix and this task's log stream; a second California run; any other state. No secrets or identifiers in your reply (prefix and folder names above are fine).

## What I did not verify
That the push and registration have happened (Ramon runs them), the task id, whether the downloads server accepts Fargate's addresses, the unzipped size and load time of the dump, peak memory, and the session spelling California uses for a full collection. These are what the run measures.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
