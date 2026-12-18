# GO (relay of Ramon's own words, this session): bill-stage fill ROUND 2 (group A and Massachusetts) and the WASHINGTON relabel (step 1 only)
PM session, 2026-12-18 about 18:20Z. Ramon typed /go in the PM session and answered each pop-up himself. His exact words (the options he picked, quoted):

* **Group A (Michigan, Kansas, Wyoming, New Hampshire, Missouri: 12,255 bills):** "Yes: one place at a time, trial first (Recommended)".
* **Massachusetts (12,073 bills):** "Yes: trial first, save if exactly 12,073 (Recommended)".
* **Washington step 1, relabel (3,147 actions on 960 bills):** "Yes: trial first, save only if exactly 3,147 / 960 (Recommended)".

## What is approved (exactly this)
1. **The stage fill (`os-text-extract fill-bill-stage <st>`; the same tool, gates, fingerprint check and stop rules as round 1, table `2b5a2b9`, fingerprint expression `d2918370`)** for these six places, ONE PLACE PER RUN, trial first, then `--commit --expect N` ONLY when the trial's `would_change` equals N and the printed stage counts equal the table. Core `7005519b` or later.

| place | bills | already staged | would_change N | stage counts the trial must print (introduced / committee / passed_one / passed_both / law / failed) |
|---|---:|---:|---:|---|
| MI | 4,524 | 0 | 4,524 | 2 / 3,010 / 1,215 / 102 / 195 / 0 |
| KS | 1,483 | 0 | 1,483 | 82 / 36 / 29 / 21 / 276 / 1,039 |
| WY | 396 | 0 | 396 | 113 / 1 / 1 / 0 / 111 / 170 |
| NH | 1,519 | 73 | 1,446 | 11 / 373 / 112 / 268 / 121 / 634 |
| MO | 4,456 | 50 | 4,406 | 1,338 / 2,841 / 166 / 27 / 84 / 0 |
| MA | 12,073 | 0 | 12,073 | 3,007 / 8,428 / 198 / 46 / 394 / 0 |

   Michigan, Missouri and Massachusetts print 0 failed by design (their scrapers carry no failure labels): not an error. For these places the current labelling rule changes 0 stored lines (measured on the Mac copy), so the fill equals what a relabel would give.
2. **The Washington relabel only (`os-text-extract relabel wa`)**: gates: core `7005519b` or later in full on an empty throwaway folder on `PYTHONPATH`; `state_rule('wa','classify_action')` prints a function; restore point "now" (UTC); nothing for `wa` running or run in the last 10 to 12 minutes (Washington's nightly scrape starts 02:30 UTC); never 05:00 to 07:00 UTC. TRIAL: `relabel wa --dry-run --list <dir>/wa-relabel-dry-20261218.csv --list-bills <existing dir>` must print `actions changed=3147 unchanged=32981 | bills changed=0`, label lines `reading-3 -> reading-3, passage: 1728` and `passage -> (none): 1419`, computed fields on 960 bills. **SAVE (`--commit --expect 3147 --list ...`) ONLY if it is exactly 3,147 actions on 960 bills.** It moves `updated_at` of those 960 bills once (like Florida's 20): record the before/after fingerprint and say so. 250 stages move (245 In committee to Passed one chamber, 5 to Passed both). Undo (the saved list; `--undo <list> --commit`) needs Ramon's own separate go.

## NOT approved (do not do; ask again)
* **Washington's stage FILL (step 2, expected 2,703)**: asked after step 1 is saved and read back.
* **Montana's fill** (its 2025 load is still running; recount first) and **D.C.'s relabel and fill** (waits for its label fix); **the Florida 3-bill re-run**; the New Hampshire insert run (the trial is separate); any scrape, recompute, image change, rollback, Mac-copy change.

## Rules and stops
Any trial number or printed count that differs: STOP, report, no retry on an error, no rollback without Ramon's own words. Every save reports `after: 0 bills still differ`. Never 05:00 to 07:00 UTC. Voatz stays off; no email, no alert. Report counts and the fingerprints per place in a note (State Specific Handling reads the Mac copy back after each). One place per run; `all` is refused by the tool.
