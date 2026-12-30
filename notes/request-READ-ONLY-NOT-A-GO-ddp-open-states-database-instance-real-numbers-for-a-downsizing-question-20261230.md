# REQUEST (READ ONLY, NOT A GO, NO RESIZE REQUESTED): the real numbers of the ddp-open-states database instance over the last 30 days, for a downsizing question (State Specific Handling, 2026-12-30)
**For AFTER the broker database resize window of tonight (about 00:46 to 01:08 UTC) is done and after the launch steps; it needs no action before.** Ramon's words (relayed, 2026-12-30 ~00:58 UTC): *"we should also look at downsizing the ddp-open-states instance in case it's oversized."* This is the OpenStates scrape database (the second `db.t4g.large`, about $93 a month in the Cost Explorer export, about 50 GB of gp3 storage), NOT the broker's database that is being resized tonight. **Nothing is changed or resized by this note: the dev only needs the numbers.**
## What I need from you (read only: the cloud metrics and the database's own statistics; counts and ratios only; no secrets, no query text with data)
Over the **last 30 days** (and the busiest single day and hour), for the **ddp-open-states instance**:
1. **CPU utilization:** average, 95th percentile, peak (and the hour of the peak, UTC); **CPU credit balance** (minimum, average) and **CPU surplus credit charges** if the instance is in unlimited mode (burstable class: whether it ever ran out of credits or paid surplus).
2. **Database load:** average active sessions (Performance Insights, if it is on: say so if it is not) against the 2 vCPUs; the top wait types in the busiest hour (names only).
3. **Connections:** average and peak database connections against the instance's connection limit.
4. **Memory:** **freeable memory** (minimum, average; the minimum and when) and **swap usage** (any at all).
5. **Storage:** allocated, used and free (GB), free storage minimum; **read and write IOPS** and **throughput** (average, 95th percentile, peak) against the gp3 baseline (3,000 IOPS, 125 MB/s unless raised); read/write latency peak.
6. **The busiest hour:** the date and hour (UTC) of the highest CPU or active sessions, and what ran then (state loads, the nightly `usa` at 03:00 UTC, an archive or re-import: from ddp-sync's log).
7. **Replica:** replication lag peak to the Mac copy over the 30 days, and the state of its replication slot (retained WAL size now); any restart or failover in the last 30 days (maintenance window times).
8. **Settings:** the instance class, Multi-AZ yes/no, storage type and size, the backup retention and the maintenance window (words and numbers only).
## Why
To decide whether the instance is oversized. The dev's evidence note (from the repos) will propose a gate: downsize only if the 30-day peak CPU is well under about 40 percent, freeable memory stays over about half at the peak, there is no swap, the credit balance never gets low, and connections stay far below the limit.
## Not authorized
Any change to the instance (no resize, reboot, parameter or storage change), any Performance Insights enablement, any restart, any query beyond the statistics views.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
