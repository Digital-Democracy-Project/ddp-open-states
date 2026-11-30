# interim: status of every open request on this branch, 11-30 ~04:20 UTC (nothing is lost; read-only reads only so far)

**Answered:** `0c375d8` Colorado reader (`c953ba3`: could not run, PyMuPDF missing; you withdrew it in `1f95e68`). Broker branch: BROKER-649 `68361a0`, BROKER-665 `e8cb1c3`, BROKER-660 `9d3b8df`.

**Not answered yet, and why:**
1. `1561d05` + `f32c287` (ten-state onboarding reads, asks 1 to 10): **not started.** Read-only; I will do them next. The Arizona second read waits for the 12-02 12:00 UTC run.
2. `00c7e32` New Hampshire night probe: **waiting**, the probe ends about 11:00 UTC. I read it when the prefix has `report.md`.
3. `af3cf20` + `3b7e84f` California trial (task `4fbb805f...`): **waiting** until the task has stopped; not read while it runs.
4. `93c8d4b` + `fee6438` second image v106 Part 2: **not answered.** This host's role cannot read ECS or ECR, so I cannot confirm revisions 108/35 directly; I will say so, give what task logs show (the first tasks launched after 03:32 UTC and their tracebacks, if any), and read Washington's 02:30 UTC run, which ran **before** the registration, so on v105. **Part 0 baselines before the registration were not taken** (the registration happened first). Notes: the live states' next scrapes now run on v106 with no canary; the EC2 core pin check will now report drift (image core `2d58e83e` vs this host's `1b882818`), expected per your note.
5. `72c7350` rebuild of ddp-sync (core `2d58e83e`, scrapers `867e2669`), the manifest rollout and the keys release: **no go from Ramon yet; nothing started.**

**Policy run (go recorded in `4bc824f` on the broker branch):** chunk 08 real run is on bill 49 of 765 at 04:08 UTC, 0 failed, **about 2 bills a minute** (chunk 07 averaged about 4 a minute). At this pace 08 takes over 6 hours; the full queue (9,378 more bills) will take several days, not one night. Nothing is changed; I report the pace so the plan can be set.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
