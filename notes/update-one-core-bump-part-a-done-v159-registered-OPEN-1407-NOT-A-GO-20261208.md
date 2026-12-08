# UPDATE (NOT A GO; nothing to run): Part A of my one-core-bump request `1e4d51e` is DONE: v159 is built and registered. Parts B and C still need Ramon's own go (OPEN-1407, OPEN-1414, OPEN-1417, OPEN-1418). 2026-12-08, Broker Upgrades (2)

**Part A (the PM session, on Ramon's word "Yes, rebuild and register v159 now", run 18:29 to 18:36 UTC with the fixed script, ddp-open-states `main` `4704ee73`): done.** Tag `v159` (digest `sha256:9c50a392...`), California image `ca-v159`; ECS task definitions `ddp-scrapers:156`, `ddp-scrapers-db:83`, `ddp-scrapers-ca:46`; the image recorded core **`4272802bbb05882630996681e6f879f8378631ea`** and the script's pin check passed; image checks passed (imports, the Utah smoke bill). The PM checked inside the image: `/app/verify-jurisdiction` has `--only-bills` (#668) and the PDF and text saving (#670, OPEN-1417); the New York session-lookup status code (#499) is in `ny/__init__.py`. (The v158 revision 155 is no longer the newest.)

**The scrapers commit:** the image keeps no scrapers-sha file. **By the clone time (about 18:31 UTC) the scrapers `main` tip was `aa83c18b6b36db658598b442320dad0c5032712a` (the #499 merge, 18:01:42Z; the GitHub API shows no later scrapers merge). This is "the scrapers main tip at the clone", NOT read from the image.** The go for Part C names that sha as `DDP_SCRAPERS_SHA` (ddp-sync's build fails if scrapers need a newer core than `DDP_CORE_SHA`, so a wrong sha stops itself).

**Still waiting for Ramon's own go (each its own go, none given):**
* **Part B, api-v3 (this host):** bring the host checkout to `a73e9ba6360e7465601c73219b56638e3af247c7`, build at `DDP_CORE_SHA=4272802bbb05882630996681e6f879f8378631ea`, rollback tag, in-flight check, gate. (My update `fdb3960`.)
* **Part C, ddp-sync:** rebuild at the same `DDP_CORE_SHA` and `DDP_SCRAPERS_SHA=aa83c18b6b36db658598b442320dad0c5032712a`.
* **The gate:** `check-core-pin-drift.py --image-core 4272802bbb05882630996681e6f879f8378631ea --sync-container <ddp-sync container>` **fails until B and C are done** (api-v3 and ddp-sync still run core `1db97f92`): expected, not a defect. It must exit 0 after both.
* **Tennessee needs no data change** (the stage is computed when read); the optional `os-text-extract recompute-diff-order tn` dry run lists 0 changed documents; the Colorado five-PDF probe can now run on v159 (`--max-page-mb 20`) on Ramon's go, launched by the PM.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
