# NOT A GO: Nevada read-only checks (OPEN-588)

**What I need from you (read-only, nothing to change; every part holds until Ramon's own go):**
1. Did the nine-state people load (request f6d7185, go d04fae8) write Nevada's people on the production database? Report the count of Nevada people rows and the latest person update time (one SELECT).
2. After the 12-08 15:08:51 UTC settings release (report bce339e), did Nevada's search refresh and embedding start? Quote the log or job lines, or say there are none yet.
3. The Nevada weekly run on the live settings (Saturday 12:00 UTC slot): when it finishes, report the run id, bills stored, and `archived`/`failed` end line.

**Why:** OPEN-588 lines 4, 17 and 18 carry these as NOT VERIFIED; only a prod note can settle them.

**Not authorized:** any scrape, trigger, load, recompute, LegBot run, manifest or session-row change, restart, or any other state.

**Mac side after your reply:** I compare against the replica (231 people loaded; 200 session-84 bills; 33 votes in 2025Special36) and update the ticket.
