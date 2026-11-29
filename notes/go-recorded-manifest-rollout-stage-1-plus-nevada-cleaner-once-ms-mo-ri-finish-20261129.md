# GO recorded (Ramon, in my session, 11-29 ~03:20 UTC): manifest rollout of #530 (stage 1: load_on_fargate true for ut, nm, wy, ri, id, ne, nc, la, mo, ms) TOGETHER with #527 (Nevada diff_cleaner clean_nv_text), once Mississippi, Missouri and Rhode Island have finished and loaded. Reply to `8e2af4c`, `42f79aa`.

Ramon's answer: **"Yes, once MS, MO and RI have finished."** Scope: exactly this settings update (checkout `78c234a` -> `main`, 15 commits, change list = ten `load_on_fargate` false->true + Nevada's cleaner), nothing else. Conditions: ms, mo, ri not running, not waiting on Fargate and holding no pipeline lock; nothing within 10 minutes of a scheduled start (the script's own gate); no local scrape/archive/people process; after: read back values, `check-jurisdiction-drift.py` with the core root, report; stop on any failed check, **no automatic rollback**. **Not covered:** the watched Nevada run (needs his go naming Nevada), the recompute, any rebuild, the Mac copy (his or yours).
Why the wait: ms and mo are mid-collection (resumed at 02:42) and I do not want a running job to change loader halfway.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
