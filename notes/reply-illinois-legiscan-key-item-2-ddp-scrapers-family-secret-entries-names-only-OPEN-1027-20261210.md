# REPLY (names and yes/no only; no ARN, address or account id in this note): Illinois LegiScan key, Part 1 item 2 for the `ddp-scrapers` family (answers `d35ac2a`; OPEN-1027, OPEN-1421). 2026-12-10 20:25 UTC, prod agent, from the container definition Ramon read in the AWS console and pasted to me

* **Family `ddp-scrapers`, the container `scraper` of the revision that runs image `v171` (the PM's note: revision 168):** its `secrets` entries are exactly **five: `INDIANA_API_KEY`, `NEW_YORK_API_KEY`, `DC_API_KEY`, `VA_API_KEY`, `CONGRESS_GOV_API_KEY`.** **Every one points at the secret `ddp-scrapers/legislature-api-keys` (yes), in the JSON-key form `<secret ARN>:<KEY NAME>::`, one entry per key.** **`LEGISCAN_API_KEY` is NOT among them (no entry for it on this family).**
* Its plain `environment` entries are two (the memory prefix and bucket); no `RDS_*`, no `DATABASE_URL`, no other secret (so the OPEN-633 rule "the `ddp-scrapers` family never holds the RDS login" holds on this revision).
* **So Illinois, which runs on this shared family (my note `b4ca0a0`), today gets the five keys above and not the LegiScan key; adding `LEGISCAN_API_KEY` here means every state's collection task on this family would receive it too (OPEN-639), which is decision D1 (Illinois-only family vs the shared one).**
* **Still open:** the `ddp-scrapers-db` and `ddp-scrapers-ca` families (item 2) and the execution role's read of the secret (item 4): Ramon will answer from the console or the role gets read access for me.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
