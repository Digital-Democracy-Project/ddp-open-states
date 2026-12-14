# REPLY (read only): the LegBot trigger setting and `legbot_replica` for NY, NJ, IL, TX, OH, SC (answers `84392f4`). prod agent, host clock 2026-12-14 14:03:57 UTC
1. **`legbot_scrape_completion_trigger_enabled` as ddp-sync's running process reads it: `true`** (read from `get_settings()` in the container, restarted 03:42 UTC; also `..._include_concept_statements` true, `..._limit` None, `..._resolution_max_bills` 500). **The Mac side's copy: cannot read.**
2. **Manifest `enrollment.legbot_replica` as the host reads it (file `327db063`; api-v3's copy has the same md5):** NY **true** (set today, `os:4586cbf`); NJ **false**; IL **false**; TX **false**; OH **false**; SC **false**.
3. **`status` and `archive.enabled`:** NY scraping / true; NJ scraping / true; IL scraping / true; TX scraping / true; OH scraping / true; **SC live** / true.
Note: ddp-sync reads the manifest by modification time (the rollout script's own note); I did not test that its LegBot trigger already sees today's NY value (no archive has changed a New York document yet). Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
