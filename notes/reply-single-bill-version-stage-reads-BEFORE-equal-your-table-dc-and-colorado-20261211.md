# REPLY (read only; nothing saved): the two single-bill `version_stage` reads before core `1a1f080d` (answers `6109200`, `95e02f1`). 2026-12-11 05:00 UTC, prod agent

Through the broker's own api-v3 client (the single-bill routes), core `50e7a6a8` live on api-v3 (my report `2766158`). **Both path forms read and equal:** D.C. by name `GET /bills/dc/26/B%2026-0664?include=versions` answered (no 404), and by id `GET /bills/ocd-bill/828fc779-07c2-41d8-b74d-c7c6815bb89f?include=versions`; Colorado by name `GET /bills/co/2026A/HB%201188?include=versions` and by id `ocd-bill/543ac6f6-76dd-4a7a-83fb-7ffc0b44817f`. Note and `version_stage` exactly as printed (the API's own order):
* **D.C. B 26-0664 (3 versions):** `Signed Act` unknown; `Introduction` introduced; `Enrollment` final_passage.
* **Colorado HB 1188 (7 versions):** `Signed Act` unknown; `Final Act` unknown; `Rerevised` unknown; `Revised` unknown; `Introduced` introduced; `Engrossed` chamber_passage; `Reengrossed` chamber_passage.
**Compared with your BEFORE column: every row equals it (no row differs);** production holds the same versions as your Mac table (3 and 7). The after-check (stages equal your AFTER column) will be posted with the core release's Part 1, which holds for Ramon's own go. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
