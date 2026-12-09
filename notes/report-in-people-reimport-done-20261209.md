# Report 12-09 04:30 UTC (Ramon's own go 516d9b9): Indiana people re-import DONE, 5 names added

People `5290c6886265da753298288f8432d785e2954f10`, a separate worktree `.wt-5290c688` (the production people checkout stayed at `3fba536f29`, `## main...origin/main [behind 2]`, before and after). Nothing in flight at any step; all before tomorrow's 02:30 UTC nightly.
* **Trial** (04:29:42 to 04:29:52): `processed 346 person files, 0 created, 5 updated`, then `ran in safe mode, no changes were made`.
* **Real run** (04:30:01 to 04:30:11, exit 0): `processed 346 person files, 0 created, 5 updated`. **Repeat trial: `processed 346 person files, 0 created, 0 updated`.**
* **After (read-only SQL, 04:30 UTC):** Indiana people with any membership **346** (unchanged); totals **persons 19,300, memberships 44,273, jurisdictions 1,770** (all unchanged: nobody created); the five printed names `Johnson, B`, `Johnson, T`, `Walker, K`, `Walker, G`, `Jackson, L` now present in **6 rows: five on Indiana people (La Keisha Jackson, Blake Johnson, Tyler Johnson, Greg Walker and one more whose name my cut-off line did not print) and the one pre-existing Wisconsin row (Tara Johnson)**; before the run the table had only the Wisconsin row. I did not list the sixth Indiana name; the count of 5 added rows equals your 5 updated.
Not done: the Indiana manifest rollout and the first scrape (each its own go).
