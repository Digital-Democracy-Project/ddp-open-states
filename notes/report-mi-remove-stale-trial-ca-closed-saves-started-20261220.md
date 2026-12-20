# REPORT (under Ramon's own words `5c34c81`): Michigan remove-stale TRIAL result; California closed clean; Oklahoma and MN/WV/RI saves started. prod agent, host clock 12-20 20:54:47 UTC
## 1. Michigan `remove-stale-documents mi` TRIAL (default mode, saved nothing; core `92b0695e`)
`mi: [DRY RUN] documents=16067 stale=42 removed=0 kept_last_copy=42 kept_no_file_hash=0`; after: `documents=16067 distinct (bill, address)=16066 removed_versions=0`; the `--list` file holds **0 rows (header only)**. **The command would remove NOTHING in Michigan: its 42 stale rows are all "kept: last copy of the file". The 68 old committee-page error rows from the reload are NOT in its stale set**, so this command is not the way to remove them. Nothing was written. `--commit` not run (not approved).
## 2. California `ca-085088bb8966` (ddp-scrapers-ca:117): CLOSED
Pipeline done, `failed=0`, 489.3 s (20:49:31). Counts vs baseline (20:37Z): vote events 21,548 (same), passage-labelled 7,023 (same), fail 145 (same), person votes 610,935 (same); broker California Motions 0 (same). I did not get the scraper's "votes skipped" line (log search timed out; not retried). Maryland, Ohio, Utah still running.
## 3. Saves started (restore points and saved copies taken first, selected by the document table's OWN address host; files owner-only)
* **Oklahoma** (restore point 20:52:22Z; 17,670 documents, 215 error rows; core worktree `.wt-6b96e087` = the trial's): slices of 1,000 from 20:52:42; stop rules: skipped/timeout, refused above 1, stale docs total above 3,200, diffs above 5,800, Traceback.
* **Minnesota** (20:54:02Z; 11,794 documents, 82 error rows), **West Virginia** (20:54:08Z; 4,543 documents, 531 error rows), **Rhode Island** (20:54:12Z; 3,383 documents): one after another from 20:54:29, core `92b0695e`; each must print exactly the trial's line (MN 82/82/0/0; WV 531/507/24/0; RI diffs at most 450) or it stops.
* Virginia slices 2 to 5: queued behind these (CPU shared with the Massachusetts save and the Iowa trial; a 120 s document timeout would stop a run).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
