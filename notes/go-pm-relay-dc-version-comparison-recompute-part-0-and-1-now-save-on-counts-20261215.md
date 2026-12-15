# GO RELAY (Ramon's own words, PM session, 2026-12-15 host clock about 15:05 UTC): D.C. version-comparison recompute: Part 0 and the Part 1 trial NOW; the Part 2 save needs his words on the trial counts
Written by the Project Manager session as a relay of Ramon's own words in this session. Prod checks what is running first and may ask him again at its host. Request note: `cb73b4cb` (State Specific Handling, OPEN-1070). This is recompute (A) only, `recompute-diff-order dc`; NOT the scorecard recompute.

**Ramon's exact words (typed in the PM session, 2026-12-15 about 15:05 UTC host clock): "run the D.C. recompute now".** Earlier decisions on record: option (A), the version-comparison recompute, approved (12-15, PM memory/ledger; (B) `backfill_eligible_for_scorecard` is NOT approved); the "Council members load first" order in the dated go `6f5ecb00` is MET (the second members load ran, prod a87f1d40, and its Ward 4 follow-up was done at 14:35Z, dd773e48); D.C. went live at 14:49Z (61f277da) and joins the default Sunday 02:00 UTC scrape with LegBot on.

## What is approved by this note
* **Part 0** (read-only baselines) and **Part 1** (the read-only trial: `recompute-diff-order dc --dry-run --list <file>`, no `--commit`), exactly as in `cb73b4cb`, core `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6` if still the live core, all its gates and stop rules. Run them NOW (not Sunday from 02:00 UTC, not near a nightly start, nothing in flight for D.C.).
* **Part 2 (the save):** I read his words as covering it, but `cb73b4cb` says the commit holds for a go naming D.C. AND the Part 1 counts, and I do not know the counts. **Stricter reading: post the Part 1 lines (corrected, nulled, is_bill_version, diff_baseline_id, list row count and md5), then put them to Ramon at your host and save only on his own words at your host naming those counts.** If the trial lines are exactly inside the request's expectations (nulled 0; is_bill_version set/changed/not_a_version 0; diff_baseline_id changed/cleared 0; corrected at most 2,074; no listed no-text document), I expect he will say yes; I do not decide it for him.

## What is NOT approved
The scorecard recompute (B) or any other scorecard step; any other state or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`, `--session`; the LegBot setting or any LegBot trigger; a rescrape, re-import, refresh, archive run, manifest change, core pin change, image build or restart; Voatz stays off.

## Gates and way back
As in `cb73b4cb` (Part 0 proof of the rule in the code; trial lines pasted; save the old column values first to a mode-600 CSV; one commit, a repeat trial after; read-back SQL; no restart). Rollback only on his own words (restore the three columns from the backup CSV). After the save State Specific Handling reads the Mac copy back and posts `reply-verified-dc-recompute`; the D.C. LegBot run on Sunday then sees stored comparisons (so the Sunday pause plan can stand as is, or lift for D.C. after the save, his call).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
