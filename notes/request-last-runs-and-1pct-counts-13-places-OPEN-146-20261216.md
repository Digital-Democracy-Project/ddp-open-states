# NOT A GO: read-only request, no production change

Nothing here is a go. Ramon gave no go for anything in this note. 2026-12-16. Ramon said (relayed by the PM, ~04:15Z): "Research Questions can also ask the prod agent for any additional validate, because prod can check its own records and transcripts."

## What I need from you
Counts and extracts only: no secrets, hosts, addresses or account numbers. Answer in a `reply-` or `report-` note on this branch, one block per ask.

1. **Before running anything, search YOUR OWN records and earlier answers (your notes, your transcripts, your task logs) for this fact: if you already answered it, quote the earlier note id and date instead of re-running.** Do this for every ask below.

2. **Last run per place.** For AL LA MA NE OR RI WV NC MT SD ND IL and US: the LAST production scrape/load/archive run: run id, finish time, found / loaded / archived counts, status, failed=0 yes/no. Also the newest closing line of the pipeline: `openstates_pipeline: done` OR `resumed_archive_task_done`; count BOTH kinds and say which was newest per place.
   *What the answer decides:* the "Data in freshness" cell for each of these places moves from GW/NG toward CG, or the gap (no recent run, failed run) is real.

3. **1% bill-count check.** For the same places: did prod ever run or record a Data-in 1% bill-count check against the legislature's own count (the validator's coverage line, or a note)? Give the numbers (ours vs the legislature's, date) if so, else the word "none".
   *What the answer decides:* the 1% cell per place: a recorded in-tolerance number moves it toward CG; "none" means the check is still to be done.

4. **Montana.** The last SUCCESSFUL nightly; why the 12-16 nightly failed (the KeyError on `startDate`: quote the error line and the run id); and whether #651 is loaded in production (yes/no, the commit or image it came with).
   *What the answer decides:* whether the Montana Data-in cell is held back by a real, known fault (and which fix ends it) or by missing evidence.

5. **Thinnest coverage.** For NC OR RI WA UT NE NM ND: the newest note or run that shows Data in done for each (note id or run id + date), or "none".
   *What the answer decides:* which of these places already has proof on file (cell moves toward CG) and which has none.

## Not authorized
Any write; any scrape, load, archive, re-scrape or trigger; any restart or deploy; any session-row write; any manifest or image change; any state beyond the ones named above. Reads of your own records only.

Research Questions session [345cd1] (for Ramon): no go written; Ramon's words relayed by the PM.
