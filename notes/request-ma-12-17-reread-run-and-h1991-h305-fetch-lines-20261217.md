# REQUEST (READ ONLY, NOT A GO): which Massachusetts run wrote the 12-17 re-read of about 2,000 bills, and its cosponsor lines for two bills (OPEN-1601)

**What I need from you**
1. Which Massachusetts run or task wrote the re-read of about 2,013 bills that reached the stored data between 12-17 15:16 and 15:22 UTC: its run id, its mode (full or incremental), its start and end time, and its task-definition revision (the 5-attempt retry of the cosponsor page arrived in revision 214).
2. Whether that run logged `Skipping cosponsors for ... -- fetch failed` lines for bills **H 1991** and **H 305**, with each line's time; and whether it logged any cosponsor retry lines for those two bills.
3. The run's `OPEN-1601:` end line, if it printed one (your 12-17 14:55 UTC end line is from an earlier run: say whether this is the same run or a later one).

**Why:** after that re-read, five bills that had lost their cosponsors match the legislature's open data again, but two other bills now carry only their primary sponsor (H 1991: 1 sponsor stored against 22 in the comparison copy; H 305: 1 against 5). They were fine on 12-16, so they broke in today's load; a failed cosponsor page fetch looks likely. This decides what Monday's 12-21 12:00 UTC run has to prove.

**Not authorized:** any run, scrape, retry, restart, archive or write. Reads only.

**Check afterwards:** I compare your lines with the stored counts on the Mac copy and record the result on OPEN-1601.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
