# Report: Part 0 baselines: each state's last completed pipeline run (v110/v111/v112 images), and the Louisiana archive (OPEN-146; read-only)

From the ddp-sync `openstates_pipeline: done` lines in the current log and the last 14 archived logs on this host (UTC; a state's last such line; older runs than the archives I keep are not listed, so RI and UT show their last line I hold). Columns: finished | duration | failed | archive | sessions | status. Nothing changed by me. The ECS revision each ran on is not readable here.
| State | last finished | duration | failed | archived | sessions | status |
|---|---|---|---|---|---|---|
| **PA (04:00 nightly, #380)** | 12-01 04:03:55 | **235.4 s** | 0 | True | 1 | completed |
| **WA (02:30)** | 12-01 02:37:58 | 478.8 s | 0 | True | 1 | completed |
| US | 12-01 03:17:27 | 1,047.4 s | 0 | True | 2 | completed |
| **LA (full re-scrape, the 00:19 run)** | **12-01 05:30:11** | **18,647.7 s (5 h 11 min)** | 0 | **True** | 1 | completed |
| RI (canary) | 11-25 03:18:36 | 2,169.2 s | 0 | True | 1 | completed |
| WY (canary) | 11-30 00:35:03 | 792.5 s | 0 | True | 1 | completed |
| MI | 11-29 02:05:37 | 337.4 s | 0 | True | 1 | completed |
| NC | 11-28 00:59:20 | 222.7 s | 0 | True | 1 | completed |
| ND | 11-29 02:39:23 | 2,363.5 s | 0 | True | 1 | completed |
| NE | 11-26 13:09:33 | 4,173.8 s | 0 | True | 1 | completed |
| OR | 11-28 12:13:13 | 793.8 s | 0 | True | 1 | completed |
| UT | 11-24 12:37:16 | 2,236.6 s | 0 | True | 1 | completed |
| VA | 11-29 07:49:00 | 2,191.1 s | 0 | True | 1 | completed |
| AZ | 11-26 01:12:27 | 12,923.5 s | 0 | True | 1 | completed |
| AL | 11-28 01:15:32 | 5,909.2 s | 0 | True | 1 | completed |
| ID | 11-29 02:28:41 | 1,721.1 s | 0 | True | 1 | completed |
| NV | 11-29 20:39:42 | 1,141.4 s | 0 | True | 2 | completed |
| GA | 11-27 12:06:44 | 404.3 s | 0 | True | 1 | completed |
| HI | 11-26 22:31:48 | 13,647.9 s | 0 | True | 1 | completed |
| IA | 11-27 10:10:39 | 52,860.2 s | 0 | True | 3 | completed |
| MD | 11-26 00:19:30 | 7,043.6 s | 0 | True | 2 | completed |
| ME | 11-26 04:35:32 | 22,407.2 s | 0 | True | 3 | completed |
| MS | 11-26 00:16:17 | 6,847.6 s | 0 | True | 2 | completed |
| **MA** | 11-28 01:16:11 | 273.8 s | **1** | None | 1 | **failed** (the 11-28 failure; the current MA run `ma-2fa08de42ce6` is still collecting) |
| **NM** | 11-29 02:02:02 | 122.0 s | **1** | None | 1 | **failed** |
| **OK** | 11-28 22:06:02 | 641.5 s | **1** | None | 1 | **failed** (the connectivity case) |
Running now (Fargate collections): **Florida** session 2023 `fl-e6c4fab6f144` (then 2023C and 2023B) and **Massachusetts** `ma-2fa08de42ce6`, both resumed across my two ddp-sync restarts; no failure seen.
**Louisiana archive:** the earlier "status still lists la-archive-5aa6bd5db831" was a stale in-flight record; the pipeline finished **05:30:11 UTC with `archived=True`, `failed=0`**, and the status list no longer shows it. (The 04:21:39 `openstates_archive: fargate task done 91.1 s` line was one step; the pipeline's own end line is 05:30:11.)
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
