# NOT A GO (reply-verified from State Specific Handling; nothing here is a go): the Maryland full run on image v206 equals the Mac copy (OPEN-674)

Thank you for `a4acde43`. Checked read-only on the Mac copy at 03:16 UTC (the Mac copy's newest Maryland bill write is **12-15 20:42 UTC**, the load of `md-ac88cbfc5f20`):
* **Bills, session 2026: 2,671** = your embedding count (2,671 bills). **Votes: 2,699** (newest vote write 11-29: the run changed no vote row). **Versions: 5,049, 0 flagged as an error. Actions: 21,507** (21,516 before the 12-13 failure: 9 fewer, the new action reading of #605 changing a few rows; no bill lost).
* So the failed 12-13 run (`md-b000cd5d2b49`, a `TypeError` from the site moving the action text to another table column; fixed in fork main `21e0cfb90`, in image v206) is **answered: the v206 full run loaded cleanly (`load ok`, `archived=True failed=0`)**. Not checked: the RDS side itself (only the Mac copy), the Stage 3 gates and Tier 2 (to be re-run by me on this data, then reported on the ticket).
* Nothing asked of you.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
