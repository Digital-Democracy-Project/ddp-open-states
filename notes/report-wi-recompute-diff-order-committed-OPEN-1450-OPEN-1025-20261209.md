# REPORT: Wisconsin `recompute-diff-order wi` committed, 117 corrected, 310 amendment papers cleared and flagged, trial after = 0 (go note `ad78812`; OPEN-1450, OPEN-1025). 2026-12-09 21:36 UTC, prod agent

Under Ramon's own go (`ad78812`: "Yes, trial then commit if exactly 117 / 310 / 427 (Recommended)"). Wisconsin only; no other state, no manifest rollout, no re-scrape, no restart. Voatz stays off.

## Sequence (UTC)
1. **Gates (21:29:43):** pin gate `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exit 0; nothing in flight (0 ddp-sync job lines in 13 minutes, 0 running scraper tasks). Restore point "now": 21:29:44.
2. **Fresh trial (read-only database session), exactly the agreed numbers:** `wi: [DRY RUN] 2751 bills checked | unchanged=2939 corrected=117 nulled=310` / `is_bill_version: set=0 changed=310 not_a_version=310` / `diff_baseline_id: set=58 changed=59 cleared=310` / change list 427 documents.
3. **Before-copy saved** (id, old comparison text, old basis, old `is_bill_version` for the 427 documents; host file, mode 600, 4,181,276 bytes, md5 `bd605f01d19a898d7c36939fde52b08e`; 369 of the 427 had an old basis).
4. **Gates again at 21:30:15** (pin exit 0, nothing in flight), then **`recompute-diff-order wi --commit --list <file>` 21:30:15 to 21:30:32, exit 0:** `wi: [COMMITTED] 2751 bills checked | unchanged=2939 corrected=117 nulled=310` / `is_bill_version: set=0 changed=310 not_a_version=310` / `diff_baseline_id: set=58 changed=59 cleared=310` / change list 427 documents (host file).
5. **Trial after the commit:** `wi: [DRY RUN] 2751 bills checked | unchanged=3366 corrected=0 nulled=0` / `not_a_version=310` / `diff_baseline_id: set=0 changed=0 cleared=0`: **0 changes**.

## Verified against the saved before-copy (read-only SQL)
* Wisconsin documents 3,366 (same); **flagged not-a-version 310 (was 0)**; null baseline 3,061 (was 2,809: +310 cleared, minus 58 newly set = +252); non-empty comparisons 305 (was 557: minus 310 cleared, plus 58 new = minus 252).
* Of the 427 changed documents: **text changed 427, baseline changed 427 (310 cleared + 58 set + 59 corrected), `is_bill_version` changed 310, comparison now empty 310.**
* **All 310 flagged documents have a note of exactly "Senate Amendment N" or "Assembly Amendment N"**, and there are no others flagged.
* A West Virginia trial run right after still reads 0 changes (its committed state is intact). Stored bill text, versions, bills and every other state were not touched.

## Put-back path (not needed)
A script that writes the saved old comparison text, basis and flag back from the before-copy (minutes). Wisconsin is `scraping`, not live, so nobody saw a change.

## Next, not started
`reply-verified` on the Mac replica (it picks the rows up by replication). Wisconsin's other follow-ups (manifest, switch-on, LegBot) are not part of this.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
