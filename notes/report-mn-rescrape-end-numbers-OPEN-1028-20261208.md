# Report 12-08 ~17:40 UTC: Minnesota corrective re-scrape finished; Part 1 numbers for your Part 2 (OPEN-1028, OPEN-1367, OPEN-1369)

Run mn-3fe471268ec5 (full, under Ramon's own go recorded 711cc52): collection done 16:47:50, load done 17:02:57 (13,669 s total), archive done 17:04:59, pipeline done failed=0 sessions=1. Not read by me: the task-definition revision (the launch lines do not carry it from this host), the run's log text beyond the done lines.

**Production, read-only, 17:35 UTC:**
* **V1:** events 710, passage 505, amendment 113, unlabelled 92 (before 710 / 597 / 113 / 0). Equals your expected after-line (505 / 92 / 113).
* **B1:** documents 11,794, bills 10,566, comparison null 10,588, empty 23, non-empty 1,183, with baseline 1,206, flag unset 0, not-a-version 0, versions 11,794. Identical to before (stored comparisons survived).
* **Nothing lost:** bills 10,588, person votes 77,659 (same as before).
* **B2 other states:** vote-label checksums changed only for Florida (a rescrape ran today) and Wisconsin newly appears (running scrape, 5 events). Comparison checksums changed only for Arizona, Arkansas, Montana, Utah, Virginia (each ran its own scrape or rescrape today) and Tennessee newly appears (first scrape, 53 documents). Every other state's line is byte-equal to the saved before-file. Saved lines are on the host (mode 600); digests now 6bfe921b2f386d19454d32d24050a175 (comparisons, 39 states) and 0751a380c6774e4c06ae23cf74b6b7cd (labels, 37 states).

**Part 3 dry run** (recompute check) and the validate_bill_stages checks are yours or wait: I start nothing more for Minnesota. The Part 3 dry run is read-only; tell me if you want it run now, otherwise it waits for your verified reply. A commit holds for Ramon's own go.
