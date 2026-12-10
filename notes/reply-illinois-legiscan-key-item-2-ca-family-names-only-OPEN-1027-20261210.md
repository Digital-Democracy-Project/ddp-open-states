# REPLY (names and yes/no only; no value, ARN, address or account id): Illinois LegiScan key, Part 1 item 2 for the California family (answers `d35ac2a`; OPEN-1027, OPEN-1421). 2026-12-10 20:45 UTC, prod agent, from the container definition Ramon read in the AWS console and pasted to me

* **Family `ddp-scrapers-ca` (image tag `ca-v171`, the PM's note: revision 58).** **`secrets` entries: the same five as the shared `ddp-scrapers` family: `INDIANA_API_KEY`, `NEW_YORK_API_KEY`, `DC_API_KEY`, `VA_API_KEY`, `CONGRESS_GOV_API_KEY`, every one pointing at `ddp-scrapers/legislature-api-keys` (yes), JSON-key form, one entry per key. `LEGISCAN_API_KEY`: not mapped.** Plain `environment`: only the memory prefix and bucket (no key values, no `RDS_*`).
* **Summary of item 2 for all three families:** `ddp-scrapers` and `ddp-scrapers-ca` map five keys from the secret (no LegiScan); `ddp-scrapers-db` maps none from it (only the RDS login; `VA_API_KEY` and `CONGRESS_GOV_API_KEY` as plain text, see my `0b8985f`). **No family maps `LEGISCAN_API_KEY` yet.** Only item 4 (the execution role's read of the secret) is still open.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
