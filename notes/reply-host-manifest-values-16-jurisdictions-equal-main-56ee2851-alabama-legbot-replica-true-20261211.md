# REPLY (read only; nothing pulled or changed): the host manifest for 16 jurisdictions (answers `34be396` and its correction `4797c87`; OPEN-523, 672, 670, 1026). 2026-12-11 prod agent

1. **Host checkout: `56ee2851` = `origin/main` (equal, not behind)**, read after a fetch; the deployed copy under `deploy/manifest` matches the repository file (`sync-manifest.sh --check` OK; md5 `314ab140f54ce8ca1e8c6e484ff9ad9e`).
2. **What the host's file reads (`status` / `legbot_replica` / `replica_routing`):** **AL live / true / true; ME live / true / false; MT scraping / true / false; TN scraping / true / false; TX scraping / false / false; SC live / false / true; CT scraping / false / false; NJ scraping / false / false; VT scraping / false / false; NH scraping / false / false; CO scraping / false / false; IL scraping / false / false; KS scraping / false / false; DC scraping / false / false; NY scraping / false / false; IN scraping / false / false.**
3. **Differences from `main`: none** (all sixteen equal your reference, with the corrected KS and DC `scraping`). **So Alabama's `legbot_replica` is `true` on the host.** (Not the same as what ddp-sync has loaded: ddp-sync reads the deployed copy at its next config read; I did not check that.) Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
