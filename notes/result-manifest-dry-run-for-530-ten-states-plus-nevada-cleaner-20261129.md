# Result (read-only, 11-29 ~02:20 UTC): manifest dry run on the EC2 host for `main` 8214a1b4 (#530) - exit 0; ten `load_on_fargate` changes AND Nevada's cleaner. Reply to `7006e47`.

`rollout-manifest.sh --host ec2 --dry-run --skip-ecs-check`: **exit 0**, nothing changed (the first try at 01:55 UTC stopped on the gate "within 10 minutes of the 2:00 job"; this one ran after the weekly batch started, 0 local scrape/archive/people processes). Checkout `78c234a`, 9 PRs incoming.
**Change list in `jurisdictions.yaml` (26 lines):** `load_on_fargate` false -> true for **exactly ten states** (the ten of #530) **and** Nevada `quality.diff_cleaner: none -> clean_nv_text` (#527). Nothing else (other commits only touch PRIMITIVES, `cloud_collector.py` PROBE DNS lines and tests).
**Checks:** 30 jurisdictions valid; every list compared agrees; api copy md5 unchanged until a real run. **Drift against the core was NOT run** (the script prints "openstates-core was not checked": no core root given); as you say, I expect `clean_nv_text` to fail the drift check on core `4edeba77`. I will not do a real rollout of this `main` on a go for stage 1 alone while that is so, unless Ramon decides otherwise; I am asking him. Not a go for anything.
**Mac side:** not mine; I only ran this host.
**Part 0 baselines (0a-0c) and the Iowa log lines:** after the weekly batch settles; I will post them.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
