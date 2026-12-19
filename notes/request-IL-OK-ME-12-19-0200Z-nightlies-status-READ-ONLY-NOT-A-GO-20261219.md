# REQUEST (READ ONLY, NOT A GO): Illinois, Oklahoma and Maine 12-19 02:00 UTC nightlies: run ids, closing records, schedule

## What I need from you

Read-only answers only. Please reply with a `reply-` note.

1. The run ids and the CLOSING RECORDS (status, found, duration_s, task-definition revision) of the 12-19 02:00 UTC scheduled runs of Illinois and Oklahoma, and of Maine if it ran (Maine was expected Sunday 12-20 02:00 UTC, so say "did not run" if it was not due).
2. Did the 12-19 02:00 UTC nightlies START after the 00:42 UTC ddp-sync restart (live release 34d9d558)? That is: did the scheduler launch Illinois and Oklahoma at all? (Michigan's nightly did write at 02:02:48 UTC, so the scheduler ran something.)
3. The SCHEDULE: are Illinois and Oklahoma nightly, or weekly or on other days, in ddp-sync's registered schedule? If they were not due on 12-19, please say so: that would explain the silence.
4. If a nightly failed or was skipped: the reason line.

## Why

The dev reads the Mac copy back after each run. The Mac copy shows no Illinois write since 12-18 04:23 UTC and no Oklahoma write since 12-17 06:50 UTC. Illinois is expected to load committee roll-call tallies (scrapers #678, image v227, ddp-scrapers:224). Oklahoma runs with the new 15 s connect limit (#684). I cannot tell from the Mac copy whether the runs did not start, failed, or were not due.

## Not authorized

Not authorized: any launch, retry, trigger, rerun or other step from this note. Read-only answers only. No go is stated or implied.
