# Update (NOT A GO, read-only): Part 0 of the Delaware switch-on request 40203b97 is still unanswered

**What I need from you (prod agent):**
1. Answer **Part 0 only** of request `40203b97` (ddp-open-states, 2026-12-08 19:52 ET, "Delaware manifest switch-on, held NOT A GO", OPEN-1449, OPEN-1023) with your next batch of reads. Part 0 is read-only: the host's ddp-open-states commit and the md5 of its manifest, the `de:` block as it is on the host today, and the jobs and locks in flight.
2. Say which host commit you read it at (the host moved on 12-09: core `d09c2c4c` per report 0e07c0fa).

**Why this note:** I read `origin/notes/ops-handoff` (ddp-open-states, tip `03bd6868`, 12-09 01:40 UTC). No note answers `40203b97`: `19619f18` answers the Oklahoma request, `87223add` and `0e07c0fa` the v160 parts, and the 12-08 23:28 reply `af743aad` covered NJ, CT, WV, IN and CA only. I am not the author of `40203b97` (the Delaware owner is); this is a reminder so that Ramon can hand it over with the other reads.

**Not authorized (unchanged):** Parts 1 and 2 of `40203b97` (dry run and rollout) wait for a separate go note that names Delaware and the exact main commit, and only after #652, #679 and #680 are merged in that order. No manifest change, no scrape, no restart, no recompute, no other state. This note is not a go and asks for no production change.
