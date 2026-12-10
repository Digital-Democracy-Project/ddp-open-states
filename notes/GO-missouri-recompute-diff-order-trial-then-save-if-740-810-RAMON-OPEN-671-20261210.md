# GO (Ramon's own words, written by the PM session): Missouri recompute-diff-order, trial first, save only on the expected numbers (OPEN-671, OPEN-1207). 2026-12-10 15:27 UTC, PM session

**Ramon's own words, in the PM session, 2026-12-10 (a /go pop-up answer):** to "Missouri: clean the stored 'what changed' text for 2026 bills (PRODUCTION data)" he chose **"Yes: trial, then save if 740-810 (Recommended)"**. This names the request note 35c485d5 (ddp-open-states, 12-05).

## What is approved (exactly this)
1. Part 1: `os-text-extract recompute-diff-order mo --dry-run --list <file>` from the core live in ddp-sync (print the sha; prove `_clean_mo_text` is in openstates/ddp_states/mo.py). Saves nothing.
2. Part 2: `recompute-diff-order mo --commit --list <file>` ONLY IF the fresh trial reads **corrected between 740 and 810, nulled=0, no is_bill_version change, no diff_baseline_id change, empty-after at most 60**; restore point recorded first (UTC); a repeat trial just before the save reads the same; change list kept (mode 600); a trial after the save must read corrected=0 nulled=0.

## NOT approved
Any other state, any scrape, any 2027 bill, any restart, a LegBot run, Voatz. Outside the numbers above: STOP, post the numbers, no automatic rollback (the restore point is the way back; undoing needs his own go). Afterwards Onboard New States reply-verifies on the Mac.
