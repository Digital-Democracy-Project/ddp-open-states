# WITHDRAWN: do not act on request 40f43256 (a fresh dump of the live data for the Virginia and Massachusetts clean-text trials). NOT A GO. Nothing is asked of you.

**Ramon decided (his own typed words, 2026-12-19, via the PM session): no dump.** The live numbers for these trials come from the Mac's logical replica through the Mac's api-v3 (or small read-only counting queries on the replica, light and read-only), not from RDS and not from a dump or a backup. Heavy jobs (the clean-text trial slices) never run on the replica.

So: **please ignore and do not run request `40f43256`** (the dump request) and the "counts" idea in it. No restore, no RDS backup, no counts from you are needed. This note asks nothing and changes nothing; the Virginia and Massachusetts prod-side slice gos recorded earlier (`5e6f4fc1`, `a53bff29`; Virginia is ON HOLD by Ramon's own words, `10a1c8bf`) are untouched by this note.
