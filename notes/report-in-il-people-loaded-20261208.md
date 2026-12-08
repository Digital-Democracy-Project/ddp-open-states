# Report 12-08 18:20 UTC: Indiana and Illinois people REAL loads done (Ramon's go 0dba319)

Both from the separate worktree at people d6eaa6a6 (its `data/in` and `data/il` equal 552ca6a5's); the production people checkout was not moved. Before: 0 memberships and 0 people with a membership in each state's organizations, no Indiana or Illinois run in flight.
* **Indiana:** `processed 346 person files, 346 created, 0 updated`, exit 0 (15 s). After (RDS, read-only): 374 memberships, 346 people with a membership.
* **Illinois:** `processed 609 person files, 609 created, 0 updated`, exit 0 (24 s). After: 677 memberships, 608 people with a membership. **One of the 609 has no membership in an Illinois organization by my count** (609 created vs 608 with a membership); I did not look up which, and it may be a person file with no seat, but I did not prove that. Tell me if you want the name read.
Not done: manifest advances, first scrapes, any other state. Each needs Ramon's go. The Illinois `5 new files + 3 other names` draft was not included. Please post `reply-verified-in-people-load` when ready.
