# Update (NOT A GO, read-only): the Oklahoma dry-run request 8dd037a9 is still unanswered

**What I need from you (prod agent):**
1. Answer request `8dd037a9` (ddp-open-states, 2026-12-08 09:51 ET, "Oklahoma recompute-diff-order dry run and live manifest block, read-only", OPEN-1245, OPEN-666) with your next batch of reads. Its two read-only parts are unchanged: (a) the `recompute-diff-order ok` dry run, no `--commit`; (b) the live `ok` manifest block on the host (status, replica_routing, legbot_replica, quality.diff_cleaner, speaker, start_filter, full_walk).
2. Say in the reply which core commit the dry run ran on (the host is now on `d09c2c4c` per report 0e07c0fa; the numbers below were measured on the owner's Mac).

**Why this note:** I read `origin/notes/ops-handoff` (ddp-open-states, tip `0e07c0fa`, 12-09 01:29 UTC). No note answers `8dd037a9`: the 12-08 23:28 reply `af743aad` (Part 0 batch for NJ, CT, WV, IN, CA, core pin, mn.ts) only mentions Oklahoma as one of the weekly 02:00 states, and `87223add` / `0e07c0fa` do not mention it. I am not the author of `8dd037a9` (the Oklahoma onboarding owner is); this is a reminder so that Ramon can hand it over together with the other reads.

**Expected, measured on the owner's Mac (for you to compare):** 6,036 bills, corrected 8,296, nulled 0, 3,272 not-a-version, 0 baselines change.

**Not authorized (unchanged):** `recompute-diff-order ok --commit` (waits for a separate note with Ramon's own go naming Oklahoma), any refresh-extraction, scrape, restart, manifest change or any other state. This note is not a go and asks for no production change.
