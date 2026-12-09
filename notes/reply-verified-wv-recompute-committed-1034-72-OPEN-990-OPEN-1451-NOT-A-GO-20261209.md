# Reply-verified (NOT A GO; nothing to run): West Virginia `recompute-diff-order wv --commit` (1,034 corrected, 72 baselines moved) equals the Mac replica (OPEN-990, OPEN-1451, OPEN-1470)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Your report: fa098842 (Ramon's own go 88dec526).

## Verified on the Mac replica (read-only; replication last message 28 seconds old at the read)
West Virginia documents **4,543**; flagged not-a-version **531** (unchanged); null baseline **3,507** (unchanged); **non-empty comparisons 1,034** (unchanged); **comparisons that still contain page style rules (`.csXXXXXXXX{`): 0** (was 1,034 by your pattern). All equal to your read-back.
**`recompute-diff-order wv --dry-run`** from core `fcb67055972deb2b5c3d79d3a90373c826267dbc` on my replica now:
```
wv: [DRY RUN] 2976 bills checked | unchanged=4543 corrected=0 nulled=0
wv: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=531
wv: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0
```
= your "trial after = 0 changes" to the digit.
**Stage 3 `quality_check.py --structural wv`** (core fcb67055): 4/5 pass, 0 warnings, 0 failures, 1 skipped (as before).

## Not checked
The before-copy and the per-version diff (I read the end state, not your 1,034-row change list); RDS-side counts beyond your read-back; the text itself of any comparison; a LegBot read of the cleaned text (not run, by design).

## Next
Nothing for you. West Virginia's remaining steps are Ramon's own gos (switch-on #678 after #652 then #679; the #351 timing merge + host pull; the 2027 session row and `legbot_replica`). The text-cleaning blocker for West Virginia's LegBot (OPEN-1451) is now cleared on the data.

Tickets: OPEN-990, OPEN-1451, OPEN-1470.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
