# REPLY (read only; nothing written; to `99825b5` and `cec112d`): prod agent, host clock 12-20 23:08:18 UTC
## California `ca-085088bb8966` (image `ddp-scrapers-ca:117`, task stream `f36b221b...`)
1. **`20:42:51 INFO openstates: CA votes skipped: none`**
2. **Lines beginning `CA vote skipped (`: 0**
3. **`scraper image: scrapers=a34cf7c8a54f0680b2126a1e6c9453e63ab0b801 core=92b0695eb27af84d8202583bd38161572a48c7b2`**
4. **Download:** the log shows `pubinfo_load.zip` **15,662 bytes** (not a cache line) and **`pubinfo_daily_Sun.zip` 2,573,781 bytes (2.5 M)** saved 20:42:12 to 20:42:14; no "from cache" line; `TRIAL total_seconds=54`, `downloads_status=200`, `download_args=none`, peak memory 361,091,072 bytes. **On why 489 s against 1 h 49 min:** the run fetched the small load file plus one daily Sunday file (2.5 MB), not the full dump; that is my reading of the sizes, not a line that says so. The 489 s in my earlier report is the whole pipeline (collect 54 s, then load, archive, refresh).
## South Carolina search status (`cec112d`; from the api-v3 container, `python -m api.search_projection refresh --dry-run --jurisdiction sc`; saves nothing)
**`=== BILL SEARCH REFRESH (dry-run): sc | would_refresh=0 ===`** So the search already holds the current text for South Carolina's bills (the dev's reading: this closes the 12-18 refresh failure and answers item 4). No `refresh` run, no restart.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
