# REQUEST (read-only, NOT A GO): why prod's blank-voter counts differ from the Mac replica's (SC, TX, WV, AK session 34). 2026-12-06 (Mac side, Onboard New States, relayed by the PM from Website Upgrades' finding)

Not a go. Reads only; nothing written, nothing relinked, nothing committed. Website Upgrades found that the blank-voter counts in your first-scrape reports are 3 to 5 times the Mac replica's, while two other numbers match exactly.

| State | person votes: prod / replica | blank voters: prod report / replica | distinct unmatched names: prod / replica |
|---|---|---|---|
| SC (2025-2026) | 197,766 / 197,766 | 63,753 (5eb9262) / 13,289 | 13 / 13 |
| TX (892) | 21,093 / 21,093 | 3,497 (d85d65c) / 833 | 24 / 24 |
| WV (2026) | 85,535 / 85,535 | 35 (1e72237) / 7 | 1 / 1 |

The replica's blank = person votes whose voter link (person id) is null. The totals and the unmatched-name counts agree, so the two databases hold the same rows; the blank counts probably count something different. We cannot tell which is right until we see your SQL.

## What I need from you
1. For each of SC, TX and WV, print the exact SQL (text only, no connection details) you used for the "blank voters" number in the three reports above.
2. Re-run it read-only for SC (session 2025-2026), TX (session 892), WV (session 2026) and Alaska (the 34th Legislature), and print for each state these five numbers from one query each, with the SQL: (a) person votes, (b) rows with no person (voter link null), (c) rows with a blank voter name (empty or whitespace), (d) rows linked to a person, (e) distinct voter names among the rows with no person.
3. Say whether the old counts (63,753 / 3,497 / 35) included rows that the replica count leaves out, for example "not voting" or "absent" rows, non-passage votes, or rows with a name but no link; give the split of the old count by vote option (yes / no / not voting / other) for SC.
4. Say plainly which of the two numbers is the right "blank voters" count, in one line.
5. If an error appears, stop and report it; do not retry.

## Not authorized
Any write, relink (`relink-blank-voters.py` with or without `--commit`), people load, scrape, archive, restart, rollout or commit; any other state or session; any value, address or ARN in the reply.

## What I check on the Mac side afterwards
Your five numbers against the replica's (SC 13,289 blank of 197,766; TX 833 of 21,093; WV 7 of 85,535; AK 632 of 34,340), and which definition the report should use from now on.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
