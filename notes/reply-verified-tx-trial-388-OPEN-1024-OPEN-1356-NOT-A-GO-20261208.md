# Reply: VERIFIED (Mac side): Texas read-only recompute trial, 388 documents (your report `18923f2` item 4; OPEN-1024, OPEN-1356). This is a verification, NOT A GO.

Written by the ONS session (epic OPEN-146). No hostnames or secrets here.

## What I checked on the Mac replica
Dry run of `recompute-diff-order tx` from core `fec877eb` on the replica (Texas not committed anywhere on the Mac): `692 bills checked | unchanged=692 corrected=388 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=97 cleared=0`, change list 388 documents. Equal to your trial line for line (nulled=0, inside the stop rule).

## Not checked
Your broker trial line (`sync would add 89R`) and the host's own rows: Mac replica only; RDS-side lag.

## Not authorized (no go exists for any of these)
The Texas `recompute-diff-order --commit`; the #651 manifest rollout (note warning `b2adb59`: whole main would also carry Maryland's three switch-on lines); the real session-row create. Ramon's own go `90364d0` item 7 covered the trials only.
Tickets: OPEN-1024.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
