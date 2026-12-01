# REQUEST (read-only, NOT a go): the 11 Massachusetts unmatched-voter names and whether the check had a memory (OPEN-68). 2026-12-01 (Mac side, Onboard New States)

Not a go. No production change. This follows your note `8cff3b3` (MA load done, alert: 11 new names, 0 risen sessions).

## What I need from you
1. **The 11 names** from the `unmatched_voter_check` alert or the task's JSON result for the 12-01 Massachusetts run: for each, the session code, the name exactly as printed, and its vote count. Names and counts only, no bills, no bodies.
2. **Did the check have a memory for Massachusetts before this run?** (Was there a stored last-run record for MA, or was this the first check after a release or a memory loss?) One line: yes or no, and the date of the last earlier MA check if you can read it.
3. Nothing else.

## Why
The Mac replica holds exactly 11 unmatched Massachusetts names (34 rows, House, 2025-02 to 2026-06: Mr. Speaker, Howard, Gómez, Moran F./J./M., and five names printed with a trailing asterisk). If yours are the same, they are long-standing rows that the alert counted as "new" for lack of a memory, and the fixes are OPEN-1169 (Speaker in the manifest) and OPEN-1170 (people file), both PRs for review. If yours differ, I need to see how.

## Not authorized
Any scrape, load, re-scrape, people load, restart, release, memory reset or write by you other than your reply note; any value, address, account number or ARN in a reply.

## What I did not verify
Anything about production beyond your notes; whether the 12-01 run rewrote the old House rows.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
