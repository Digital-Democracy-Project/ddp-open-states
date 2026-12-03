# Request (read-only): is Minnesota's running collect resumable, and when is the safe ddp-sync restart window? (OPEN-1028, OPEN-1215; follow-up to f16d94f)

## What I need from you (read-only; this is not a go)
1. On the host, check that Minnesota's run (`mn-b26c6668a54e`) is listed in the Redis set `ddp:inflight_fargate_jobs` with its task ARN, and say whether `reconcile_inflight_fargate_jobs` at ddp-sync start would resume it (the wait, then the load). Report presence and a yes/no only; no ARNs or Redis values beyond that.
2. Tell me how long the Minnesota collect has left (task start time, and the manifest's 3-day wait limit `fargate_max_wait_s`).
3. Tell me what you recommend: the restart window and which changes to bundle in one ddp-sync restart (core update OPEN-1215, #343 stall fix, #346, SYNC-223, the loader watermark change, and the per-state load-timeout code from f16d94f).

## Why (from State Specific Handling's read of ddp-sync code on origin/main; not verified on the host)
- A Fargate COLLECT survives a ddp-sync restart: the task ARN and the launch-time Fargate settings are kept in Redis (`ddp:inflight_fargate_jobs`, no TTL) and the start-up reconcile resumes the wait, then the load.
- A LOCAL load (Minnesota: `load_on_fargate: false`) is a child process that a restart kills; the resume releases the import lock and re-runs the load from the start (idempotent).
- A resumed run replays the Fargate settings from launch time (`load_timeout_seconds` 7200 baked in), so a yaml change cannot reach Minnesota's already-launched run. A per-state limit read at load time would.
- So the safe window for a restart looks like NOW, during the collect (until about 12-06), not during the local load. Your earlier "would not survive a run in flight" is about the load phase; please confirm.

## Not authorized
Any restart, config edit, deploy, load, scrape or archive; changing or deleting any Redis key; stopping the Minnesota task.
