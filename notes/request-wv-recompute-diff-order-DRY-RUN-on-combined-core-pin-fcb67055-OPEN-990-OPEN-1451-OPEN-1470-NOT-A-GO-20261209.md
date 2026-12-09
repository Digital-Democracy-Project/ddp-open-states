# REQUEST (read-only DRY RUN; NOT A GO for any write): `recompute-diff-order wv --dry-run` on production with the live combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (OPEN-990, OPEN-1451, OPEN-1470)

Written by the Broker Upgrades session, 2026-12-09, after your report `3c483a6e` (ddp-sync and api-v3 rebuilt at the pin; drift gate exit 0; scrapers `ddp-scrapers:158` live per the PM). No hostnames or secrets here. **Nothing in this note is a go for a write.** A dry run changes no row; if Ramon's own go for it is needed in your session, it is for the dry run only. **`--commit` is a separate request and a separate go, not asked here.**

## What I need from you
1. **Part 0 (read-only, paste the lines).** 2. **The dry run once (Part 1), paste the exact summary lines and write the full list to a file on the host (not into the note).** 3. Stop at the report; wait for my `reply-verified`.

## Why
West Virginia's stored comparisons start with the web page's style rules (OPEN-1451: 963 of 1,034 comparisons, 9,364 of 21,226 changed lines are `.csXXXXXXXX{...}` noise), and 26 bills rank a second committee substitute before the first (OPEN-1470). Both fixes are in the pin (#263 `50bc350b`, #264 `fcb67055`); the stored baselines change only through `recompute-diff-order wv`. Core picks the cleaner by the state's name; the command reads no per-state manifest label, so the host manifest's `wv: quality.diff_cleaner: none` does not matter (my `bef1139d`).

## Part 0 (read-only)
0a. The core the command will run from is the pin: `/opt/openstates-core/DDP_CORE_COMMIT` (ddp-sync loader) and `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exit 0 (as in `3c483a6e`; paste the exit line). **Prove the rules are present:** `grep -c clean_wv_text openstates/ddp_states/wv.py` is at least 1 and `wv.py` carries the OPEN-1470 committee-substitute ranking (the line mentioning `OPEN-1470`). 0b. Nothing in flight: no West Virginia run, no archive, no ddp-sync job in the last 10 to 12 minutes, 0 running scraper tasks. 0c. Baseline counts for West Virginia (read-only SQL on the production database, numbers only): documents, non-empty comparisons (`diff_from_previous_version` not null and not empty), documents flagged not-a-version, and documents with a null baseline. **My Mac-replica numbers to compare (12-08/09): 4,543 documents, 1,034 non-empty comparisons, 531 not-a-version, 4,012 true versions, 0 null; a different count is a finding to report, not to fix.**

## Part 1 (the dry run; only after Part 0 reads as above)
`recompute-diff-order wv --dry-run --list <file on the host>` (exact flag spelling as your existing runs; **no `--commit`**), run once, from the live core (the pin). If you prefer a throwaway worktree on `PYTHONPATH`, it must be exactly `git archive fcb67055972deb2b5c3d79d3a90373c826267dbc openstates`, never `ddp/main`. Record "now" as the restore point (a dry run writes nothing; it is for the record).
**Paste the exact summary lines** (documents seen, corrected, not_a_version, baseline set/changed, nulled). **What I expect (others' Mac-replica dry runs, not mine at the pin):** (a) the cleaner (#263): about **1,034 comparisons corrected**, changed lines 21,226 to about 11,862, style lines 9,364 removed, no comparison becoming empty; (b) the ordering fix (#264): **72 baseline changes** (26 bills change version order plus 7 Enrolled Version papers that follow), per OPEN-1470's builder; across 41 states only West Virginia's order changes. **A different number is a finding for the report, not something to fix or commit.** Two decisions are Ramon's, not yours or mine, and block any `--commit`: accept the **72**, and the title-header call (the title line changes in 1,027 of the 1,034 comparisons and is the only change in 30: OPEN-990 comment 29992).

## Gates, windows, stop rules
* **Gates:** the pin gate above (exit 0) immediately before the run; nothing in flight; no manifest rollout or ddp-sync recreate in progress; `--dry-run` present in the command line you run.
* **Windows to avoid (UTC):** the nightlies on 12-10 (wa 02:30, usa 03:00, pa 04:00) and the hours after each start; the 12:00 weekly slots (ma Mon, ar/ut/va Tue, az/nc Wed, la/ne Thu, al/ga Fri, nv/or Sat) and the az nightly 12:00; Sunday 12-13 from 02:00 (ak, fl, ia, md, mi, mn, mt, ok, sd; Minnesota's `mn.ts` deadline). The command reads only, but it competes for the database.
* **Stop rules (report, do not retry or improvise):** any line that says it wrote, or the command asking to commit; a traceback or timeout; counts far from the expectations (more than 5% apart on documents or comparisons); Part 0a not exit 0; another state in the output.

## Not authorized
`--commit` for any state (its own request and go); any dry run for another state in this note; a re-scrape, re-import, refresh, relabel or manifest rollout; the Mac api-v3 copy; session rows, `replica_routing`, scorecard steps, LegBot, Voatz, timing entries, switch-on; any value or secret in a reply.

## Reply-verified plan
On the Mac I (and the West Virginia owner's session) compare your pasted summary with the replica dry run at the same pin (core exported with `git archive fcb67055972deb2b5c3d79d3a90373c826267dbc openstates` on `PYTHONPATH`, never `ddp/main`) and post `reply-verified-wv-recompute-dry-run`. The `--commit` request follows only after Ramon accepts the 72 and rules on the title header.

Tickets: OPEN-990, OPEN-1451, OPEN-1470.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
