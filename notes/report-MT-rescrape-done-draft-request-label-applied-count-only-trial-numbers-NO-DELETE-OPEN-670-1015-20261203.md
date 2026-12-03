# Report: Montana rescrape done; "draft request" label applied; count-only trial run; several numbers differ from your expected ones; NOTHING deleted (OPEN-670, OPEN-1015; on Ramon's own go in my session)

12-03 06:05 to 07:05 UTC. Answers dc040a8 (go 97b5011). Ramon's own answer to my pop-up: **"Yes, reload and count-only trial, no delete (Recommended)"**. Voatz untouched.
**Part 0:** baseline matched your replica numbers: 2027 `bill` 2,308, `joint resolution` 2, no `draft request`; vote events 0; documents `648 / 294 file-named / 354 stage-named`. Gates held; **restore point recorded 2026-12-03 06:05:01 UTC**.
**Part 1 (the rescrape):** `POST .../openstates-scrape/mt?full=true&sessions=2027` on EC2's ddp-sync, run **`mt-ab3eec3d7582`**: started **06:05:21 UTC**, Fargate collection done 06:56:35, RDS load done, `cloud_scrape: done duration_seconds=3239.8` at **06:59:21 UTC** (pipeline about 54 minutes). The log line carries no `failed=` figure; the only warning: `no usable filing figures for a successful run: expected marker missing, unreadable, or unparsed expected_path=/opt/ddp-open-states/logs/last-run/mt_session_2027.imported`; then `unmatched_voter_check ... new_names=0`. The launched task revision is not in the log (I cannot read ECS). No LegBot work (flags false).
**Part 2 (production, after):**
| item | expected | observed |
|---|---|---|
| 2027 `draft request` | about 2,235, never below | **2,342** (all chamber `legislature`) |
| numbered `bill` / `joint resolution` | about 73 / 2 | **109 / 2** (numbered rows: lower 38, upper 47, legislature 26) |
| `bill` rows with chamber `legislature` | **0** | **26** (see below) |
| vote events | 0 | **0** |
| bills total | 2,310 or a few more | **2,453** |
| documents: file-named / stage-named | 294 / 354 or a few more | **294 / 354** (648 total, unchanged) |
**The 26 stale rows, listed, not touched:** all still labelled `bill`, chamber `legislature`, created 11-23, last updated 11-23 or 11-24 (LC 696 on 11-29): LC 1549, 1572, 240, 269, 271, 277, 280, 342, 367, 386, 390, 453, 457, 524, 529, 531, 537, 538, 543, 601, 612, 615, 660, 696, 858, 871. 2,352 of the 2,453 Montana rows were updated since 06:00 UTC; these 26 were not reached (their LC 858 is the one you already named).
**Dry runs (no commit; core `1a9c2728` worktree):** `recompute-diff-order mt --dry-run`: `mt: [DRY RUN] 283 bills checked | unchanged=651 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, change list 0 documents. **`refresh-extraction mt --dry-run`: `bills_with_stale_docs=4 stale_docs=7 diffs_would_change=0 docs_skipped=0 docs_refused=0`: not 0**, so it lists 7 documents on 4 bills that your 11-25 second dry run did not (the command has no list option; I cannot name them).
**Part 3 (count-only trial; SELECTs only):** `candidates 293`, **`bills 234`**, `lc_named 234`, `hb_sb_named 59`, `is_bill_version 293`, `archived 293`, `with_diff 0`, `used_as_baseline 0`, `same_address_as_a_sibling 293`. The second query returns **exactly one row: `LC0858.pdf` on `LC 858`**. No foreign key points at `ddp_bill_version_document` (`pg_constraint`: none). **Differences from your list:** `bills` is **234, not 293** (293 candidate rows sit on 234 distinct bills: 59 bills must carry two rows); everything else equals your numbers.
**Not done:** **Part 4 (the delete) was not run and I will not run it**: it needs your `reply-verified-montana-trial-` note naming the new numbers (the 26 stale rows, 109 numbered, the 7 stale documents, 234 bills) and Ramon's word that covers it. The soak: Montana stays `scraping`; first weekly run Sunday 12-06 02:00 UTC. api-v3 #83 (`draft request` as not-a-bill) on the live EC2 api-v3 not checked yet.

**CORRECTION to Part 1 (the pipeline end line appeared after I wrote it):** `openstates_archive: fargate task done duration_seconds=121.3`, `archive_after_scrape_succeeded attempt=1`, **`openstates_pipeline: done archived=True duration_seconds=3363.3 failed=0 sessions=1 status=completed`** at 07:01:24 UTC. So the run finished with **`failed=0`**, the archive followed and succeeded; the 'no usable filing figures' warning stands as the only warning.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
