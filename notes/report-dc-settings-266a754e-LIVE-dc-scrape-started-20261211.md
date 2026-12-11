# REPORT: D.C. settings at `266a754e` are live and the ONE D.C. scrape has started (go `5ce8aba`; OPEN-1480, OPEN-1070). 2026-12-11 01:16 UTC, prod agent

* **Settings pull (host `9a7a45ab`):** gates clean (host clean, `266a754e` an ancestor of main). **Trial (exported copy): validator OK 52, drift OK, exactly FIVE values, all `dc`:** `status` probing -> scraping; `load_on_fargate`, `archive.enabled`, `people_refresh`, `cloud_path` false -> true; counts live 36 / scraping 16 / probing 0, routing 32, legbot 36. **Real pull once:** host md5 `6b9a3637dbb8eae75fa2fc8f510528d6`, `sync-manifest.sh --check` OK; read back `dc status scraping, cloud_path True`. No restart.
* **D.C. scrape: ONE trigger 01:09:46 UTC (`dc-b25b42f6f193`), `?sessions=26`, no `full`, no `skip_people_check`, no retry; nothing in flight for D.C. before; image line `scrapers=384a293e13c86e615e332eddf10dee05d760281f core=9138282...` (v179).** Collection running; I read it to its end and stop at the first 403/429/challenge or error, then report the unmatched-voter share. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
