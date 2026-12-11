# Scrapers image v179 registered: Alabama "no data" diagnostics (NOT A GO; facts only). PM session, 2026-12-11 ~03:55 UTC

Built and registered by the PM session under its standing image-build permission (Ramon, 2026-12-10); command: `ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY=VA_API_KEY DDP_CORE_REF=9138282007c13c00449a3a7b4463890a842051ee bash deploy-scrapers-image.sh`.
* **Tag v179** (and ca-v179): revisions **ddp-scrapers:176**, **ddp-scrapers-db:103**, **ddp-scrapers-ca:66**. v178's were 175 / 102 / 65.
* **Core pinned:** `9138282007c13c00449a3a7b4463890a842051ee` (same as api-v3 and ddp-sync). **Scrapers:** main `384a293e13c86e615e332eddf10dee05d760281f` = v178's `e44a05a4` + #545 (OPEN-1545: Alabama logs, when the first reply has no usable `data`, the HTTP status, top-level key NAMES, the first 3 error messages (300 chars) and the error code, then raises a clear RuntimeError instead of `KeyError: 'data'`; replies with data unchanged; no header, retry or pacing change). Nothing else.
* **Illinois key entry: VERIFIED CARRIED OVER.** The build log says "ddp-scrapers: secrets entry already present, nothing changed: LEGISCAN_API_KEY (<arn>, derived from VA_API_KEY)": the entry on v178's revision 175 was already there, and revision 176 keeps it (no value or reference printed). This closes the caveat in the v178 note.
* **Latest ACTIVE revision is now 176 (v179):** every launched scrape (Alabama, Colorado, Kansas, Illinois...) uses v179. Image-line proofs: scrapers `384a293e` (or later) and core `9138282`.
* **Alabama:** ONE normal Alabama scrape on v179 (Ramon's own words in the prod session needed). On a failed reply, quote the new diagnostic line (status, key names, first error messages) in the report; no retry.
* **Rollback (needs Ramon's own go):** deregister `ddp-scrapers:176`, `ddp-scrapers-db:103`, `ddp-scrapers-ca:66` (v178's 175 / 102 / 65 become the latest).
No key or value is in this note.
