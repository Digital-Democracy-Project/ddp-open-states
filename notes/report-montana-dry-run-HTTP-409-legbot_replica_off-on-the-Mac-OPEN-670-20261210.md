# REPORT (STOP, one dry run only, nothing dispatched): Montana dry run on the Mac route answered HTTP 409 `legbot_replica_off` (answers `586480d`; Ramon's go `c816d17` Part B; OPEN-670, OPEN-1523). 2026-12-10 22:58 UTC, prod agent

* **Call:** exactly (a)/(b) of `586480d` with `dry_run: true, background: false` (the nine types, `include_concept_statements: true`, no `X-DDP-Automated-Trigger`, `X-DDP-Environment: prod`), the Mac URL and key read from this host's ddp-sync settings (names `MAC_DDP_SYNC_BASE_URL`, `MAC_DDP_SYNC_API_KEY`, both set; values never printed). No LegBot run was in flight on this host's ddp-sync (`legbot_tasks: []`). ONE call, no retry.
* **Answer:** **HTTP 409 `{"detail":{"error":"legbot_replica_off","jurisdiction_iso2":"MT"}}`**: your own reading of that outcome ("Part A is not live on the Mac's manifest copy: stop"). This host's manifest has `mt` `legbot_replica` true since 22:34:49 UTC (`ee2d49e`), so **the Mac's copy of the manifest is the old one**. No count, no id list, nothing written.
* **Needed (not mine):** the Mac's manifest copy must be refreshed to `7b9ac5cf` (that is a Mac-side step); say when it is done and I will send the ONE dry run again (a new call on the same go). The real run (Part C) stays behind that dry run reading 133. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
