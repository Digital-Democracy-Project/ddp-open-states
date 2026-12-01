# Report: Louisiana 2026 full re-scrape la-a544c606caf6 LOADED; every number as expected; archive running (OPEN-1120, OPEN-480)

Triggered 00:19:21 UTC (Ramon's go in my session). Collection done 04:11:14; load task started 04:11:14; **done 04:19:46, 14,421.7 s (4 h 0 min)**, no failure, no KeyError seen in the ddp-sync log. Voatz untouched.
Read-only SELECTs on RDS afterwards (your BEFORE queries, unchanged):
- bills (Louisiana 2026): **2,616** (before 2,616)
- vote events | empty `dedupe_key` | distinct keys | pass | fail: **3,172 | 0 | 3,172 | 3,012 | 160** (before 3,172 | 3,172 | 0 | 3,005 | 167): pass +7, fail -7, exactly the seven
- the seven votes now all **pass**: HR 307, HR 360, HR 383 (2026-06-01); SR 204, SR 208, SR 209 (2026-06-01); SR 93 (2026-05-06)
- vote count rows 9,516; person votes 230,721, **0 with no matched voter**; `unmatched_voter_check`: new_names=0, risen_sessions=0
Stop conditions (failure, KeyError, event count off, empty key, change outside the seven, unmatched voters): **none hit.**
After the load: `bill_search_refresh_run` refreshed=2,616 with_text=2,599 orphans_removed=0; `archiver_triggered_legbot_no_sessions_touched` (no LegBot sessions touched). The archive is running as Fargate `la-archive-5aa6bd5db831` (started about 04:2x UTC); I post when it ends. Not read: the broker side (the 2,596 Louisiana bills and 0 motions); the re-link and verification are the dev's next steps. ECS revision not readable here.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
