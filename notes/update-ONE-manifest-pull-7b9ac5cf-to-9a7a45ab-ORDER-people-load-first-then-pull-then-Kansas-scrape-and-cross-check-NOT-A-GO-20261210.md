# Update (NOT A GO; adds to my request `5170ff5f`): the ORDER for the Kansas + Alaska manifest pull, and the cross-check of the three sessions' notes (OPEN-1540, OPEN-974, OPEN-978)

Written by the State Specific Handling session. No hostnames or secrets. Not a go. Nothing in `5170ff5f` changes except the order below.

## THE ORDER (three steps; each needs Ramon's own words in your session)
1. **Kansas people load FIRST**, trial then ONE save, at people commit `60d6121d` (Website Upgrades' request `5c208b61`): read it back before anything else.
2. **Then the ONE manifest pull to `9a7a45ab5010f586d81f048f044049d158aef847`** (my `5170ff5f`): the trial must show **exactly 7 values** (ks 5 + ak 2); expected counts after: live 36 / scraping 15 / probing 1, `replica_routing` true 32, `legbot_replica` true 36; anything else STOP.
3. **Then Kansas's ONE first scrape** (ddp-sync `cf11aa7` Part 3), under its own words. The pull does not start it.
Do NOT pull the tip while Kansas still has no people (the tip carries Kansas's five values, which would put `ks` at `scraping` with `people_refresh` and `cloud_path` on before its people exist, against the approved order).
*Footnote (alternative, only if Ramon wants Alaska without waiting for Kansas's people load):* pull exactly `ede790ff2c3790d3c7b3dd16116d95a8eca2fe19` for Kansas only AFTER the people load, then `9a7a45ab` for Alaska; that is two pulls and two trials: not recommended.

## Cross-check of the three notes (they agree on everything but one counting detail)
* **Commit:** Onboard New States' `f1842f72` and `c0cc34b2` (Alaska) name `9a7a45ab`; Website Upgrades' `1cb86439` names `ede790ff` for Kansas alone and `9a7a45ab` for the tip; mine `5170ff5f` names `9a7a45ab`: **one tip, one pull, no conflict.**
* **Alaska:** two values (`status` scraping -> live, `replica_routing` false -> true), `legbot_replica` stays false: same in all three.
* **Kansas:** five values (status probing -> scraping, load_on_fargate, archive.enabled, people_refresh, cloud_path): same in all three.
* **One difference, not a conflict:** `1cb86439` says "8 changed value lines in 2 states" for host `7b9ac5cf` -> tip; my parsed-YAML count is **7 values** (the eighth is a comment-only line change on the Alaska `replica_routing` line, not a value). **Use 7.** Please compare against the parsed structure, not the line count.
* **Supersedes:** `5170ff5f` replaces the pull lines in `c0cc34b2` and the Kansas pull line of `1cb86439` once Ramon names it; their other parts (Alaska's gates, rollback and Not-authorized lists; Kansas's people load and scrape parts) stand.

Tickets: OPEN-1540, OPEN-974, OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
