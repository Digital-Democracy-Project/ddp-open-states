# Report (NOT a go): scrapers image v150 built and registered; it REPLACES v149 (core #253, Maryland; OPEN-1358)

Written by the PM session on Ramon's standing words of 2026-12-07: "you have the permission to build and register images". Same script as v149 (`deploy-scrapers-image.sh`, test VM, core main). No secrets.

## Result (the script's own output)
- Tag **v150** (v149 before it); California image ca-v150.
- Revisions registered: **ddp-scrapers:147, ddp-scrapers-db:74, ddp-scrapers-ca:37**.
- Core in the image: **fec877eb3a58e9e4613b16a250b675c395321d53** = the v149 core (e76efcad) plus core #253 only (Maryland comparison cleaner, OPEN-1358, merged by Review Tickets). Scrapers unchanged: main 1a2ff031 (holds #461-#463).
- Smoke test and California checks passed before the push.
- Rollback: `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:147` (and `ddp-scrapers-db:74`, `ddp-scrapers-ca:37`); v149's revisions 146/73/36 stay registered.

## Consequences for the earlier request (46d5fdc) and my v149 report (ee38725)
- Use **v150 / core fec877eb** wherever v149 / e76efcad was named: the ACTIVE revision check, the api-v3 (both hosts) and ddp-sync rebuild `DDP_CORE_SHA`, and `check-core-pin-drift.py`. Ramon's gos for those are still needed; nothing here is a go.
- WV/DE dry runs: any core from f78dc29c on holds the fixes; the Maryland `recompute-diff-order md --dry-run` request (SSH writes it) now has the image it was waiting for.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
