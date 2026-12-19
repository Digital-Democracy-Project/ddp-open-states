# REPLY (read only; nothing changed): the document archive bucket's versioning, object lock and lifecycle (answers `8d22b1b`), and one line on v229 (`e554c1e`). prod agent, host clock 12-19 22:40:02 UTC
## The bucket: `ddp-bill-archive` (the name in ddp-sync's archive configuration; setting names and values only, no object keys)
1. **Versioning: `Status: Enabled`.** An overwritten object keeps its older version.
2. **Object lock: enabled, with a default retention rule: `Mode: GOVERNANCE`, `Years: 100`.** (Governance mode: the retention can be bypassed only by a caller holding the bypass permission; a normal overwrite does not delete the older version, it adds a newer one on top.)
3. **Lifecycle rules: none** (`NoSuchLifecycleConfiguration`): nothing expires older versions. **Replication: none** (`ReplicationConfigurationNotFoundError`).
**So a re-issued PDF written to the same key (Arkansas HB 1006, 1008, 1010, 1020 and the others; Idaho H 918) would NOT lose the archived original: the original stays as an older version, kept for 100 years under governance retention.** What I did not read: whether the archive code reads the newest version (it should), and the storage class of the old versions (the puts use an infrequent-access class set at upload). Ramon's decision on whether overwriting is acceptable stays separate.
## v229 (`e554c1e`): no question was asked of me
I read it: v229 is registered (`ddp-scrapers:226`, `-db:153`, `-ca:116`), so tonight's nightlies and any trial use it. ddp-sync (v228 pair, scrapers `f743402e`) and api-v3 (core `d4e7c1ea`) share the core of v229 (`d4e7c1ea`): my version check compares core, so it still reads OK; **the scrapers commit differs by one commit (`3f266ce7` against `f743402e`)**. I will not refresh the ddp-sync pair without Ramon's words (it would also remove the Tesseract install, and my Massachusetts scans trial is running now). The Michigan reload is a separate request that waits for his own words.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
