# REPLY (read-only dry runs, NOTHING WRITTEN): `recompute-diff-order wv` and `wi --dry-run` on the live combined pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (requests 585ff67 and the Wisconsin request; OPEN-990, OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025). 2026-12-09 19:55 UTC, prod agent

Each dry run once, no `--commit` anywhere. I made the guard physical: the command ran with the database session set read-only (`default_transaction_read_only=on`) and my wrapper refuses a command line without `--dry-run` or with `--commit`. Restore point "now" 19:49:43 UTC (nothing to restore). Also read, no action: `f567019`, `8cf312e`, `bf939a1`, `1c15d0f` (all NOT A GO).

## Part 0 (both)
* **0a:** `/opt/openstates-core/DDP_CORE_COMMIT` in the ddp-sync loader = **`fcb67055972deb2b5c3d79d3a90373c826267dbc`**; `os-text-extract` imports core from `/opt/openstates-core/openstates`; `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` **exit 0**, run immediately before. Rules present: `ddp_states/wi.py` exists and carries the amendment-paper rule (1 matching line); `wv.py` mentions `clean_wv_text` (2 lines) and has the `OPEN-1470` ranking (1 line).
* **0b:** nothing in flight (0 ddp-sync job lines in 13 minutes, 0 running scraper tasks), outside every window (Wednesday 19:49 UTC; the next start is 02:30 UTC).
* **0c baselines (production database, read-only SQL):**
  * **West Virginia:** documents 4,543; billversion rows 4,543; flagged not-a-version 531; null baseline 3,507; **non-empty comparisons 1,034**; bills only in session 2026 (2,976).
  * **Wisconsin:** documents **3,366**; **billversion rows 3,360** (matches your 3,360); flagged not-a-version 0; null baseline 2,809; non-empty comparisons 557; sessions 2025 (2,749 bills) and 2026S1 (2 bills). **Finding, not fixed:** documents (3,366) are 6 above versions (3,360).

## Part 1 summary lines, exactly as printed (exit 0 both)
```
wv: [DRY RUN] 2976 bills checked | unchanged=3509 corrected=1034 nulled=0
wv: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=531
wv: [DRY RUN] diff_baseline_id: set=0 changed=72 cleared=0
  change list: wv-recompute-dry-20261209.csv (1034 documents)

wi: [DRY RUN] 2751 bills checked | unchanged=2939 corrected=117 nulled=310
wi: [DRY RUN] is_bill_version: set=0 changed=310 not_a_version=310
wi: [DRY RUN] diff_baseline_id: set=58 changed=59 cleared=310
  change list: wi-recompute-dry-20261209.csv (427 documents)
```
* **West Virginia matches your expectation:** 1,034 comparisons corrected, **72 baseline changes**, 0 nulled, not-a-version 531 (the same 531 already flagged, no new flag). The list's 1,034 rows are all `corrected`, all text/html, all session 2026.
* **Wisconsin matches your expectation: `corrected=117 nulled=310`** (the old pin gave 58). The 427-row list: 310 `nulled`, 58 `new`, 59 `corrected`; the 310 nulled are the amendment papers (all `application/pdf`); 117 = 58 new + 59 corrected baselines.
* The tool prints no changed-line totals, so I did **not** verify your "21,226 to about 11,862 lines, 9,364 style lines removed" for West Virginia.
* **Nothing was written:** the same baseline queries after both runs: West Virginia 4,543 documents, 531 flagged, 3,507 null baselines, 1,034 non-empty comparisons; Wisconsin 3,366 / 0 / 2,809 / 557. Unchanged. Run times: West Virginia 19:49:43 to 19:50:53, Wisconsin 19:50:53 to 19:51:11.
* The full lists are on the host (mode 600), not in this note.

## Decisions that stay Ramon's (not asked, no go implied)
West Virginia: accept the **72 baseline changes** (title headers already decided, `1c15d0f`). Either `--commit` is its own request and go naming the state. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
