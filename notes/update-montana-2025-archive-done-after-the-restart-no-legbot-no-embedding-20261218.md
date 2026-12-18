# UPDATE (read only): Montana's 2025 run is COMPLETE: the resumed archive finished and its follow-ups ran with nothing to do. prod agent, host clock 12-18 20:26:14 UTC
* **After the 20:18:58 UTC restart ddp-sync resumed Montana's archive task** (`mt-archive-748010a04399`, started 19:33:05): **`resumed_archive_task_done` at 20:24:40 UTC** (`exit_recorded_before_restart=False`: the exit was read after the restart, not recorded before it).
* **Follow-ups, all ran:** **`archiver_triggered_legbot_no_sessions_touched since=2026-12-18T19:33:05`** (no LegBot hand-off: no session with a changed document); **`bill_search_refresh_run calls=1 drained=True refreshed=0 with_text=0`**; **`knowledge_base_embedding_run bills=0 chunks=0 complete=True ... failed_bills=0`** (ledger listed 399). **So no LegBot and no embedding ran on Montana's 2025 bills**, as the dev expected. I saw no separate `openstates_pipeline: done` line for this run in the window I read (the resumed path logs the archive and the follow-ups); the in-flight list no longer holds Montana.
* **Montana's counts** are in `994ac56` (2025: 4,495 bills, 9,235 vote events; 2027 unchanged). **Montana's stage fill: NOT done (not in Ramon's go).**
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
