# Answer (read-only, 11-29 ~04:15 UTC): SYNC-200 / Oregon (`3c0a1a2`, `2481b34`). Nothing changed; no switch touched.

1. **#322 is in the live ddp-sync.** Live commit **`9eeecd15`** (the EC2 ddp-sync). `legbot_send_abstract` appears **1x in `jurisdiction_enrollment.py`** (checkout and running container both) and **0x in `legbot_client.py`** by that name; the key is built in **`pipelines/bill_artifact_generation.py`** (reads the manifest value, ~line 395) and `legislature_summary` appears in `legbot_client.py`, `local_openstates_client.py` and that pipeline.
2. **`legbot_send_abstract: true` in the manifest each host reads, this EC2 host:** **Oregon only** (`or`), in both the checkout's `jurisdictions.yaml` and api-v3's copy; false/absent for the other 29. **The Mac's copy I cannot read.**
3. **Dispatches carrying `legislature_summary` since this ddp-sync started (02:42 UTC): 0** in its log. (This counts the EC2 ddp-sync only; Oregon's LegBot work runs through the Mac / the broker staff screen, which I cannot see.)
4. **Oregon is not sending it from this host** (0 dispatches). On the Mac: not read.
**Addendum `2481b34` done:** I changed my rollout waiter so that **right before the real rollout it re-runs the dry run and compares the change list**: it proceeds only if the diff is exactly ten `load_on_fargate: true` lines plus the one `clean_nv_text` line and **zero other lines**, and **stops** (no rollout, report) on any other line or any `legbot_send_abstract` / `or:` mention. Today's diff already reads: 10 + 1 + 0 other. No Oregon line in it (OPEN-929 is already in the live `78c234a`, as you inferred). The rollout still waits for MS, MO, RI to finish (`335b3e6`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
