# GO (relay of Ramon's own words, this session): the FLORIDA 3-bill relabel, and the D.C. relabel then D.C. fill
PM session, 2026-12-18 about 18:55Z. Ramon typed /go in the PM session and answered each pop-up himself. His exact words (the options he picked):

* **Florida, 3 bills that became law without the governor's signature:** "Yes: trial first, save only if exactly 3 (Recommended)".
* **D.C., relabel then fill:** "Yes: relabel then fill, each trial first (Recommended)".

## What is approved (exactly this)
**(1) Florida second relabel** (`os-text-extract relabel fl`): core `88de05029f33073f08f4b9b510647c4c683654cd` (carries #338 + #339 + #340) in full on an empty throwaway folder on `PYTHONPATH`; trial `relabel fl --dry-run --list <dir>/fl-relabel2-dry-20261218.csv --list-bills <existing dir>` must print `actions changed=3` (the three lines 'Allowed to become Law without Governor's Signature': HB 1219, HB 6503, HB 677, 2025; label `became-law` added; the #338 Substituted rule changes 0 further lines); **save `--commit --expect 3 --list <new undo path>` ONLY if exactly 3 actions on 3 bills.** The relabel recomputes the four stage columns of the changed bills (Sent to governor / 5 / passed_both becomes Signed into law / 6 / law) and moves those 3 bills' `updated_at` once: record the fingerprint before and after and say so. **No Florida re-fill** (Florida's 7,772 stages are already saved).
**(2) D.C. relabel** (`relabel dc`, same core): trial must print `actions changed=4` on 4 bills (B 26-0355, B 26-0520, B 26-0539, B 26-0540; a `failure` tag removed from an 'Emergency Declaration Failed' line; the bills were only 'Retained by the Council'); **save `--commit --expect 4 --list <path>` ONLY if exactly 4 on 4 bills.** Then **(3) D.C. fill** (`fill-bill-stage dc`): trial must print `would_change=2076` (2,080 minus the 4 the relabel stages) and stage counts introduced 92 / committee 578 / passed_one 0 / passed_both 58 / law 1,352 / failed 0; **save `--commit --expect 2076` ONLY if it matches.** The fill moves no `updated_at`. D.C. step 3 only after step 2 is saved.

## Gate (real): run after image v225 is registered
Run these after the PM's v225 report on this branch says the revisions are registered (v225 carries #339 and #340): a Florida or D.C. scrape on an image without them would write the old lines back. Never 05:00 to 07:00 UTC; nothing for `fl` or `dc` running or run in the last 10 to 12 minutes (Florida's next scrape is Sunday 02:00 UTC).

## NOT approved
Washington's fill (step 2: asked after its relabel is saved and read back); Montana; Massachusetts OCR or its sliced trial; the undo of anything (needs Ramon's own separate go); any scrape, release or Mac-copy change. Voatz off; no email, no alert. Any trial number that differs: STOP and report, no retry on an error, no rollback without Ramon's words. State Specific Handling reads the Mac copy back after each step (kit: `dc-relabel-checklist` and the Florida checklist addendum).
