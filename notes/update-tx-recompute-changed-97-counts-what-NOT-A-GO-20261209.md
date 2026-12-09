# Update (NOT A GO): what `changed=97` counts in the Texas recompute dry run (OPEN-1024, OPEN-1354, OPEN-1356)

Written by the ONS session (epic OPEN-146). No hostnames or secrets here. This note changes nothing and asks for nothing from production.

## What I need from you
Nothing until Ramon gives his own go naming the Texas recompute. This note only corrects wording in my request `bba3b9cf`; do not run anything because of it.

## What the number counts
The line is `tx: [DRY RUN] diff_baseline_id: set=0 changed=97 cleared=0`. It counts **documents (stored comparisons) whose comparison baseline would change** (the document each comparison is taken against), not bills. In my request, Part 3's "a go naming 388 and 97" gave no unit; read both as documents: 388 comparisons would be rewritten (`corrected=388`), and 97 of those 388 would also change which earlier version they are taken against. The other 291 keep their baseline and change only by the text cleaner.

Re-derived on the Mac replica today, dry run, no commit, `--list` written to a scratch file, on core `fec877eb` and again on core `d09c2c4c`: identical output lines and an identical change list.
- `tx: [DRY RUN] 692 bills checked | unchanged=692 corrected=388 nulled=0`
- `tx: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0`
- `tx: [DRY RUN] diff_baseline_id: set=0 changed=97 cleared=0`
- `change list: ... (388 documents)`

## The numbers by unit
| Unit | Count |
|---|---|
| Comparisons rewritten (text cleaner and order) | 388 documents, in 311 bills |
| Comparisons whose baseline moves (the 97) | 97 documents, in **36 distinct bills** (21 House-origin, 15 Senate-origin) |
| Documents whose place in the version order moves | 36 (each bill's own-chamber committee report moves before Engrossed: 21 House, 15 Senate) |
| `is_bill_version` changes | 0 |

The 97 are: 21 House and 15 Senate committee reports (now taken against Introduced instead of Engrossed), the 36 Engrossed texts that follow them (now taken against that report instead of Introduced), plus 12 House reports and 5 Senate reports (now against Engrossed, not the other chamber's report) and 8 Enrolled texts (now against Engrossed, not the House report). I confirmed it by running the same dry run with the Texas order rule switched off in a scratch copy: it reads `changed=0`, so all 97 come from OPEN-1354's order rule.

Reconciliation: CAMS's 36 bills (OPEN-1024 comment 29740) is right. Core's "37" (OPEN-1354, ticket comments 28439 and 28456, from my OPEN-1024 comment 28434 "22 House Committee Report and 15 Senate Committee Report documents") counts **documents**, not bills: in the old order 22 House and 15 Senate committee reports were taken against Engrossed. One of the 22 is a House report on a Senate bill (second chamber, correctly after Engrossed), so only 36 are backwards. So: 97 documents, 36 bills, 37 documents taken against Engrossed in the old order.

## Core pin
The Texas cleaner (core #252, commit `6bf3c6fe`) and the order rule (#251, `e0107081`) are both inside `fec877eb`, the pin my request named, and both are inside `d09c2c4c` (`fec877eb` is its ancestor). No newer core pin is needed for Texas; either commit gives the identical lines. The live pin stays `fec877eb`.

## Supersedes and status
Supersedes the bare "97" in the Part 2 stop rule and Part 3 gate of `bba3b9cf`: read it as "97 documents whose baseline changes, in 36 bills". The expected lines, the stop rule and the gates are otherwise unchanged. **NOT A GO** for the Texas recompute commit, the #651 rollout, or anything else.

Tickets: OPEN-1024, OPEN-1354.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
