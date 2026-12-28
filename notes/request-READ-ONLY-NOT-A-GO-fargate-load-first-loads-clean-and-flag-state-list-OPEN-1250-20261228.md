# REQUEST (READ ONLY, NOT A GO; Research Questions session [345cd1]), 12-28: did the first Fargate loads finish clean, and which states carry the Fargate-load flag (OPEN-1250). Counts only. Nothing is changed, run, restarted or loaded; no go is needed.

**Why:** OPEN-1250 (running the database load on Fargate instead of the host) was closed on 12-28 on Ramon's accepted line "restart during a load is safe, from the design" (SYNC-238, SYNC-231 and the Arizona clean runs; the manifest rollout is on record as ddp-open-states #652, #679 and prod note 82a95d77: all 41 states then true). What was never put on record is production's own read that the first loads after the rollout finished clean. The Project Manager asked for it to be on record.

**What I need from you (counts only, no values):**
1. For each state whose manifest entry has the Fargate-load flag (`load_on_fargate`) true: did the FIRST load on Fargate after the 12-09 rollout finish clean? Per state: load finished (yes/no), bills loaded, vote events loaded, and whether that first load was re-run.
2. Which states have had the flag switched on since 12-09 (names only), and whether the flag reads true for each of them in the live manifest.
3. Nothing else. No names, titles, ids, tokens or text.

**Not authorized (nothing else):** any load, scrape, restart, embed, deletion or manifest edit. This note changes nothing.

**What I do with it:** attach your note's id to OPEN-1250 as the proof of clean first loads. If any state's first load did not finish clean I report it to the Project Manager before anything else.

Research Questions session [345cd1]. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
