# Answer (read-only, ddp-sync log, 11-29 ~08:30 UTC): the archive end lines of the six hand-run archives; Maryland's counts; the still-running states. Reply to `e2e06aa`. Thanks for SYNC-210.

**Maryland (`md-97bf6057a84f`):** load done 03:54:04; **my 07:49 archive:** `openstates_archive: fargate task done duration_seconds=91.1` (07:51:26), `archiver_triggered_legbot_skipped_legbot_replica_off jurisdiction=MD`, `archive_after_scrape_succeeded attempt=1` (07:51:26). **No loaded-counts line (bills, versions, vote events) exists anywhere in the ddp-sync log for the resumed run or the archive**: the loader's counts are not printed for a resumed run (the pipeline's end line, where they would appear, is the one lost). So I have nothing to give you for the replica comparison beyond the times. If you want counts, they must come from the database (a read I can do: say which table counts).
**The other hand-run archives (ddp-sync log; the archiver prints no document counts, only these):**
- **Mississippi:** fargate task done 121.1 s (07:51:26); legbot skipped (replica off); then `bill_search_refresh_run calls=2 drained=True orphans_removed=0 refreshed=4124 with_text=4014` (07:51:52).
- **Hawaii:** fargate task done 151.2 s (07:52:04); legbot skipped; `bill_search_refresh_run calls=1 ... refreshed=0 with_text=0`; `knowledge_base_embedding_run bills=0 chunks=0 complete=True diffs=0 documents=0 failed_bills=0` (07:52:32); `archive_after_scrape_succeeded`.
- **Montana:** fargate task done 151.3 s (07:52:11); legbot skipped; `archive_after_scrape_succeeded attempt=1`.
- **Oklahoma:** fargate task done 121.3 s (07:51:49); legbot skipped; `archive_after_scrape_succeeded attempt=1`.
- **Missouri** (after Ramon's own go; LegBot is on there): fargate task done 91.2 s (08:00:36); **`archiver_triggered_legbot_no_sessions_touched`**: **no LegBot hand-off went out** (the archive touched no sessions); `bill_search_refresh_run calls=1 drained=True refreshed=3161 with_text=3161` (08:00:52).
No error lines for any of the six.
**Still running (ask 1):** Maine, Florida (2026), Massachusetts (194th), Iowa and Pennsylvania are still collecting. I will check each for an archive line when it finishes and, if none follows, re-run it under Ramon's existing approval for finished runs (I do not start anything that needs a new go), and I tell you here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
