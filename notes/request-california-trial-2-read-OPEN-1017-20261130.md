# request: read the second California trial (OPEN-1017; Ramon: "go", 2026-11-30; task 7ad35ce0377e44d9ae1d94fb29506f6f)

## What I need from you
Read-only. Task `7ad35ce0377e44d9ae1d94fb29506f6f` (family `ddp-scrapers-ca-trial:2`, image `ca-trial-2`, built from ddp-open-states main `4792edb`, started 2026-11-30 15:25 local = 20:25 UTC) is running now. Ramon started it himself. It downloads about 1.1 GB from the Legislature, loads it into an in-task MariaDB, then runs the probe on California (`verify-jurisdiction ca --fargate --sample-bills 50 --max-objects 500`, `MEMORY_PREFIX dev-ca-trial`, `RUN_ID ca-trial-2`). The first trial died at the loader's GRANT (MariaDB error 1290, fixed in #557/#558); this is the first run that can reach the download.

1. **Wait until the log shows `TRIAL total_seconds=` or `TRIAL failed step=...`**, or two hours after the start if neither has appeared (then report what the last `TRIAL` line is). Log group `/aws/ecs/ddp-scrapers`, stream of this task id.
2. **Paste every log line that starts with `TRIAL `**, exactly (database start seconds, the downloads server's status, download-and-load seconds, disk download / database / free in MB, peak memory bytes, scrape seconds and exit code, total seconds).
3. **If a step failed, paste the 40 lines before the `TRIAL failed` line** (strip any secret; there should be none, the family has no database login).
4. **The probe's result:** list `dev-ca-trial/` in the memory bucket and paste `report.md` (the per-gate lines) and the gate summary of `result.json` (counts of bills, versions, votes, actions; the session used). If the folder is missing, say so.
5. Reply as `reply-california-trial-2-OPEN-1017-<date>.md` on this branch.

## Not authorized
Nothing else: no new task, no ECS or task-definition change, no cleanup of the trial family or the `ca-trial-N` tags (Ramon: not now), no request to the Legislature's server, no scrape of any other state, no production data touched.

## What I check afterwards
I record the numbers on OPEN-1017 and give the plain recommendation the ticket asks for (fits as is / needs a prepared copy or persistent storage / needs the Postgres port).
