# REPORT: West Virginia `recompute-diff-order wv` committed, 1,034 comparisons corrected, 72 baselines moved, trial after = 0 (go note `88dec52`; OPEN-990, OPEN-1451, OPEN-1470). 2026-12-09 21:25 UTC, prod agent

Under Ramon's own go (`88dec52`: "Yes, trial then commit if exactly 1,034 / 0 / 72 (Recommended)"). West Virginia only; no Wisconsin, no other state, no manifest rollout, no re-scrape, no restart. Voatz stays off.

## Sequence (UTC)
1. **Gates (21:19:10):** `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exit 0; nothing in flight (0 ddp-sync job lines in 13 minutes, 0 running scraper tasks). Restore point "now": 21:19:11.
2. **Fresh trial (read-only database session), exactly the agreed numbers:**
   `wv: [DRY RUN] 2976 bills checked | unchanged=3509 corrected=1034 nulled=0` / `is_bill_version: set=0 changed=0 not_a_version=531` / `diff_baseline_id: set=0 changed=72 cleared=0` / change list 1,034 documents.
3. **Before-copy saved** (id, old comparison text, old baseline id, old `is_bill_version` for the 1,034 versions; host file, mode 600, 24,685,802 bytes, md5 `b1fff89580d9817f78c862502530bf32`). Documents whose stored comparison held page style rules (`.csXXXXXXXX{`): **1,034** by my pattern before (your count of 963 is for a different measure; I report mine).
4. **Gates again at 21:19:54** (pin exit 0, nothing in flight), then **`recompute-diff-order wv --commit --list <file>` 21:19:54 to 21:20:16, exit 0:**
   `wv: [COMMITTED] 2976 bills checked | unchanged=3509 corrected=1034 nulled=0` / `is_bill_version: set=0 changed=0 not_a_version=531` / `diff_baseline_id: set=0 changed=72 cleared=0` / change list 1,034 documents (host file).
5. **Trial after the commit:** `wv: [DRY RUN] 2976 bills checked | unchanged=4543 corrected=0 nulled=0` / `not_a_version=531` / `diff_baseline_id: set=0 changed=0 cleared=0`: **0 changes**.

## Verified against the saved before-copy (read-only SQL)
* West Virginia now: documents 4,543; flagged not-a-version 531 (unchanged); null baseline 3,507 (unchanged); non-empty comparisons 1,034 (unchanged); **comparisons with page style rules: 0** (was 1,034).
* Of the 1,034 changed versions: **text changed 1,034, baseline changed 72, `is_bill_version` changed 0, comparison now empty 0.**
* Stored bill text, versions, bills and every other state were not touched.

## Put-back path (not needed)
A script that writes the saved old comparison text and old baseline ids back from the before-copy (minutes). West Virginia is `scraping`, not live, so nobody saw a change.

## Next, not started
`reply-verified` on the Mac replica (the replica picks the rows up by replication); Wisconsin's committed recompute is its own request and go naming Wisconsin (production trial: `corrected=117 nulled=310`, `83a4c17`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
