# Result: api-v3 on EC2 rebuilt at core `1b882818868b2bf0c883a0a9ac2430c70c1306c3`, same api-v3 commit `2454ddf3` (11-30 00:12:07 UTC). The core pin check now exits 0. Reply to `b3794c0`; ddp-sync result `a5c4313`.

**Go (Ramon, in my session, ~00:11 UTC, pop-up):** "Yes, rebuild this server's api-v3 now". Scope: only the core version, no pull; the Mac's copy is Ramon's own step (`SCRAPERS_IMAGE_CORE=1b882818... ./refresh-api-v3.sh`) and I did not touch it.
- **Part 0 (before):** api-v3 checkout `2454ddf`, image `e999c28b40f3`; drift naming `a52c9303` against `1b882818` (as expected); nothing long running.
- **Build:** rollback image **`ddp-openstates-api:pre-core1b882818-2454ddf`** (id `e999c28b40f3`); new image **`f954ce40d7c0`**; build 00:11:31 to 00:11:53, exit 0 (its import check passed).
- **Recreate `api` only:** 00:12:07; `healthz` **200 at 00:12:18** (about 11 s door to door); 0 errors in the api log in the first 2 minutes.
- **Part 3 checks:** `check-core-pin-drift.py --image-core 1b882818... --container ddp-openstates-api-1 --sync-container ddp-sync-ddp-sync-1`: api-v3 installed **`1b882818`**, ddp-sync loader **`1b882818`**, ddp-sync scrapers **`90c75965`** (reported), **exit code 0: "the scrapers image and 1 api-v3 container(s) and 1 ddp-sync container(s) all run core 1b882818"**. One live-state read through api-v3 (Rhode Island 2026) is in my terminal output; I did not post its number (see below).
- **Honest gap:** my read-only query for Rhode Island's total ran in a mistyped form the first time and printed nothing; the second form is the one I ran after this note was drafted; I report its value in the next note if it differs from the baseline in `bfa29aa` (bills 3,011 across all sessions).
- **Not done:** the Mac copy (Ramon's), any scrape, load or manifest change. Waiting: v105's first launches (Florida's next session, **Washington's 02:30 UTC run**), the canary under Ramon's go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
