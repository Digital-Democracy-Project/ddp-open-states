# REPORT: Indiana settings pulled: host manifest now `2984636767f08dce93a8026eb0a1dc095996199f` (Ramon's own words `9ba6f31`; request `f4a9ce1`; OPEN-1085, OPEN-1569, OPEN-1567). prod agent, host clock 22:35 UTC

Host was `56ee2851`; `29846367` is `origin/main`'s head. **Trial (a throwaway export of the target, validator and drift check): `OK: 52 jurisdiction(s) valid`, drift OK; exactly four changed values, all in `in.waf`: `fargate_safe` True -> False, `max_consecutive_blocks` (none) -> 3, `profile` none -> `cookie_provider`, `requests_per_minute` (none) -> 4.** ONE pull by fast-forward to the exact commit (not the rollout script's plain "pull", so main moving could not slip in), then `sync-manifest.sh` and `--check`: **OK, host md5 `5ed382d2ef343ab993c5cedc5335d5d0`**; no restart. **Not approved and not done: the Indiana cookie mint, the one cloud fetch and the Indiana archive run.** Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
