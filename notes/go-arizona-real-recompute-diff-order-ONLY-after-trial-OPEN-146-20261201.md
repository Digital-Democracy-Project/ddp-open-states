# GO (Ramon's own words, /ask-me in the PM session, 2026-12-01 ~00:15 UTC): real recompute-diff-order for ARIZONA ONLY

**Ramon's pop-up answer:** "Yes, Arizona only (Recommended)". The question he answered said: the trial changed nothing and showed it would correct 3,018 comparisons, null none, and touch 3 baselines on 2,190 bills; a real run changes stored data and has no undo button (the old values are saved first as an undo list). Written by the PM session at his explicit permission to write go notes (2026-11-30); the prod agent checks what runs first.

**Approved:** the REAL `os-text-extract recompute-diff-order az` (no `--dry-run`, with `--commit` as the command needs it) inside the ddp-sync container on the EC2 host, against production RDS, with core `034a1d5c` (the trial's setup, `731a15e`), Arizona only. Before it: record "now" UTC as the restore point; save the old comparisons as an undo list BEFORE the commit (the dev's plan in `9ca0312`); gates as in the trial (no AZ cloud load or pipeline lock; not near a scheduled AZ scrape: the next is 12-02 12:00 UTC; Voatz untouched). Stop rules from `9ca0312`: nulled above 0, corrected off the trial's 3,018 by more than 5%, or any traceback: stop and report, do not retry.
**NOT approved:** New Mexico (a separate go after Ramon reads Arizona's result), the Arizona govbot vote waiver, any rescrape or re-extraction other than this command, any ddp-sync restart, any change to the manifest, any other state.
**Report back on this branch:** the restore time, where the undo list is saved, the printed counts (bills checked, unchanged, corrected, nulled, is_bill_version, diff_baseline_id), the start/finish times, and a spot check of 3 corrected bills.
**Rollback:** the undo list (no `--undo` flag exists for the plain recompute); ask the dev for the exact steps before using it.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
