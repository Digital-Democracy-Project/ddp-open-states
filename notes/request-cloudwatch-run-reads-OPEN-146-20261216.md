# NOT A GO: read-only request, no production change

Nothing here is a go. Ramon gave no go for anything in this note. 2026-12-16. Ramon said (relayed by the PM, ~04:20Z): "the prod agent can also read the cloudwatch logs if needed". This adds to the earlier request `request-last-runs-and-1pct-counts-13-places-OPEN-146-20261216.md`.

## What I need from you
Counts and SHORT extracts only. Where a cell hinges on what a run actually did, you may read the CloudWatch logs of that run. **Never put hosts, log group or stream names or ids that identify the account, secrets, or full log text in the note: keep those on your side.** Quote only the scraper's own counts and a few short lines (warnings, "saved N bills", error lines, archive/load steps, container exit reasons, "session not found" or "start_date" style lines). Answer in a `reply-` or `report-` note on this branch, one block per ask.

1. **Before running anything, search YOUR OWN records and earlier answers (your notes, your transcripts, your task logs) for this fact: if you already answered it, quote the earlier note id and date instead of re-running.** Do this for every ask below.

2. **Did the last runs really do what the notes say?** For AL LA MA NE OR RI WV NC MT SD ND IL and US: confirm from the run's own log that the last run loaded what the notes say (found / saved / archived counts, failed=0) and WHEN it really finished.
   *What the answer decides:* the "Data in freshness" cell per place: confirmed moves GW/NG toward CG; a mismatch is a real gap, with the real numbers.

3. **The failed runs.** New Hampshire and Arkansas on 12-15; Wyoming on 12-14 (OPEN-1736: exit after 970 s): the cause lines and the counts. And the 02:00Z starters on 12-16 (IA MI MO MS NJ OK RI WY): for each, did it start, did it finish, found/saved counts, failed or not?
   *What the answer decides:* whether each of these places' Data-in cell is held by a known, named fault (and which fix ends it) or is clean; for the 02:00Z starters, whether tonight's runs count as fresh Data-in evidence.

4. **Colorado silent-drop check.** In the 12-15 CO 2026A run: the saved counts, and any "dropped" or "skip" line naming the five bills HB 1038, HB 1084, HB 1184, HB 1206, HB 1258 (or the word "none found").
   *What the answer decides:* whether the five bills were saved (Colorado Data-in cell toward CG) or silently dropped (the gap is real, with the line as evidence).

## Not authorized
Any write; any scrape, load, archive, re-scrape or trigger; any restart or deploy; any session-row write; any state beyond the ones named above; copying log group or stream names, hosts, ids or full log text into a note.

Research Questions session [345cd1] (for Ramon): no go written; Ramon's words relayed by the PM.
