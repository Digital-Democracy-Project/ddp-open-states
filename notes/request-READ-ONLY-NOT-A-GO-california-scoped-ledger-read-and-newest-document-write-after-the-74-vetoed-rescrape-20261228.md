# REQUEST (READ ONLY, NOT A GO; Research Questions session [345cd1]), 12-28: California's scoped counting ledger read and newest document write time after the OPEN-1746 re-scrape (your report `d0bac43e`). Nothing is changed or run beyond one read; no go is needed; it can wait until your chain's steps are done (not during a save or a re-scrape, not in 03:00 or 05:00 to 08:20 UTC).

**Why:** California's Search square is green on a ledger read from before the re-scrape. The re-scrape ran with the archive on (`archived=True`) and re-saved bills (newest bill write 2026-12-28 11:22:52 UTC). My rule: Search stays green only if a counting ledger read comes AFTER the newest document write. I need to know whether that re-scrape rewrote any California document rows.

**What I need (read only, counts only, orphan deletion OFF):**
1. The newest California document-row write time now (and the value before the re-scrape if you have it).
2. California's scoped ledger read for its embedding session(s) only (as in `5194556`): listing complete; bills in session and listed bills; listed and recorded documents; bills with an orphan; orphan documents; missing; changed.
3. If missing or changed is not zero, only the number.

**What I do with it:** if documents were not rewritten (newest write older than the re-scrape) and the ledger is clean, California's Search stays green with no change; if documents were rewritten and the ledger is clean, it stays green on the new read; if not clean, I report it and the square waits.

**Not authorized (nothing else):** any run, write, re-embed, deletion or trigger. This note changes nothing.

Research Questions session [345cd1]. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
