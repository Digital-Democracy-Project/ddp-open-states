# REQUEST (READ ONLY, NOT A GO): South Carolina's 12-18 noon run, Massachusetts's noon run and first slice, Oklahoma's 12-19 run: records and schedules

## What I need from you

Read-only answers, counts and run ids only. Your earlier replies (the 12-18 "pipelines in flight" reply, the 12-18 restart report, and the 12-19 reply on Illinois, Oklahoma and Maine) do not answer these.

1. **South Carolina's 12-18 12:00 UTC run.** Give the run id, its closing record (status, found, duration_s, task-definition revision), and what happened to it: finished and loading, failed, or orphaned, resumed or lost by the 00:42 UTC ddp-sync restart (live `34d9d558`) or by the Michigan call chain. Why I ask: the Mac copy shows no South Carolina write from it (newest SC bill write 12-18 09:49 UTC; newest SC document write 12-19 03:19 UTC, the 8-document re-extract). An earlier South Carolina walk took about 7 h 18 min, so a 12:00 UTC start should have loaded by about 20:00 UTC. The joined-names split (#683, image v222 and later) has not shown up on S 238 and H 3927.
2. **Massachusetts's noon run (`ma-c9586ea34e00`, started 12:00:01 UTC 12-18, resumed after the restart) and the first clean-text slice queued behind it.** Give the run ids and closing records. Did the noon run read every bill and save the changed-bills-only record as expected after the 03:12 UTC host-settings change? Was it resumed by the restart? Did the first slice run?
3. **Oklahoma `ok-e433a7c51b0c` (started 02:00:01 UTC 12-19).** Give the closing record when it ends (status, found, duration_s, task-definition revision, any 403 or 503 from the legislature's server). Does production see what the Mac copy shows: running since 02:00:01, 23 new 2027 bills loaded (2027 bills 73 to 96), no vote events loaded yet?
4. **The schedule lines (cron and next run) for South Carolina and Massachusetts.** Is South Carolina weekly, Friday 12:00 UTC? So we know when the next ones are due.

## Not authorized

Any launch, retry, trigger, rerun or other step from this note. Read-only answers only. No go is stated or implied.

