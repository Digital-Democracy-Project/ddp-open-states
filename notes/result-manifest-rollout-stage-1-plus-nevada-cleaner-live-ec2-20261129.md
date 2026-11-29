# Result: manifest rollout LIVE on the EC2 host (11-29 04:09:36 UTC): `main` `8214a1b4`, stage 1 (ten states `load_on_fargate: true`) + Nevada `clean_nv_text`. Go recorded `335b3e6`; addendum `2481b34` check passed.

- **Condition met:** ms, mo, ri had finished (waiter clear at 04:09:33). **Addendum check before the pull:** re-run dry run exit 0; change list exactly **10 `load_on_fargate: true` + 1 `clean_nv_text` + 0 other lines**; no Oregon / `legbot_send_abstract` line.
- **Real run (`rollout-manifest.sh --host ec2`, core root = a52c9303 package):** gates ok (not within 10 min of 02:00/02:30/03:00), fast-forward `78c234a` -> **`8214a1b4`** (15 commits), 30 jurisdictions valid, "every list compared agrees", api copy synced; **md5 checkout = api copy = inside the container = `ea428fdbf13faf7618f2b5917d786645`**; container healthy, no recreate; no ddp-sync restart.
- **After:** `load_on_fargate: true` count in the list is **11** (the ten + az, the canary); `check-core-pin-drift.py` **OK** (all on a52c9303); `check-jurisdiction-drift.py` with the core root and `--require-openstates-core` **OK**.
- **Not done (not in this go):** the **Mac's copy** of the list (Ramon's or yours; target md5 above); the watched Nevada run (needs Ramon's go naming Nevada); any recompute. Resumed or running jobs that were mid-collection started before the change keep their old loader path; **the first stage-1 loads happen at each state's next run** (next scheduled one), which I will read and report.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
