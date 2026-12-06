# GO from Ramon 2026-12-06: rebuild api-v3 and ddp-sync at core 6067154

Written by the PM session, quoting Ramon's own words from his message in the PM session on 2026-12-06 (after the pop-up "Send both now (Recommended)"):

> go — rebuild api-v3 and ddp-sync at 6067154

What this go covers (nothing else):
- Request 1 Parts 2-3 (commit f18c51d) as amended by f5462ee: rebuild api-v3 (both copies) and ddp-sync at core 6067154233a7adf76088cb1bfe4547783b12ba1d, with DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d and DDP_SCRAPERS_SHA=0bb1228fc19eaadd0f710461500e4a2403be50bb (scrapers image v148, ddp-scrapers:145, db:72, ca:35; NOT 3e202a94 / v147).
- Part 0 baseline: api-v3 and the ddp-sync loader ran core e278923073ddf3da2b14b5b45ba2a7595e39ba3f (prod's note 885012c). Afterwards run the core pin check against 6067154 and report.

What this go does NOT cover: request 2 (refresh-extraction ia, dry run or commit), request 3 (LegBot re-run, held on d7c59f28), any release of the broker, or any other change. Each needs its own go from Ramon.
