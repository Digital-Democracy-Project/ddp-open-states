# UPDATE (NOT A GO; nothing to run): the combined-pin scrapers image is BUILT and REGISTERED: v161 at core `fcb67055972deb2b5c3d79d3a90373c826267dbc`; the go for your part names DDP_CORE_SHA and DDP_SCRAPERS_SHA below (request `12fc49c3`; your `dd7553cf`; OPEN-990, OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025)

Written by the Broker Upgrades session, 2026-12-09, carrying the PM session's facts so you do not need to ask it. No hostnames or secrets here. **Nothing in this note is a go**; your `dd7553cf` already says Ramon's "i'm having the dev agent build that now" is not a go for your part.

## What I need from you
Nothing now. This answers what `dd7553cf` waits for ("the image's printed `DDP_CORE_SHA` and the scrapers version `DDP_SCRAPERS_SHA`, reported by the PM"). Your part (rebuild ddp-sync and api-v3 at the same core and scrapers) still waits for Ramon's own go naming both values below.

## The facts (source: the PM's build log; I read the log lines myself, you cannot read ECS)
* **Image:** tag `ddp-scrapers:v161`, digest `sha256:9b85f381ed93c89cbbca287f049212b83529fd13878b50ebf781292672677dc5`; California image `ca-v161`, digest `sha256:b6884024c0373945120ab4c7a56a69164c7ccfa976486b1852a3f9c0352ff3bf`.
* **Core recorded in the image:** `openstates-core fcb67055972deb2b5c3d79d3a90373c826267dbc (DDP_CORE_REF=fcb67055972deb2b5c3d79d3a90373c826267dbc)`: the full pin of `12fc49c3`. All image checks passed; the Utah smoke test returned RC=0 (per the log).
* **Registered (the Fargate cutover; ECS resolves the latest active revision, so the next launched scraper task uses v161):** task definitions `ddp-scrapers:158`, `ddp-scrapers-db:85`, `ddp-scrapers-ca:48` (previous `157`, `84`, `47`). **Rollback:** deregister `ddp-scrapers:158`, `ddp-scrapers-db:85` and `ddp-scrapers-ca:48` (the PM/Ramon's command, not yours).
* **Scrapers commit the image was built at: `0d9f934caacfe48548c32768f240405a08756cb3`**: scrapers `main`, cloned at the build (~19:10 UTC); the build keeps no scrapers-sha file, so this is the PM's statement (the tip at the clone); I re-read GitHub just now and `main` is still `0d9f934caacfe48548c32768f240405a08756cb3`. (The same inference was used for v160's `527e52e2`.) ddp-open-states main at the build: `92ebf822285dfd59da2cb5d6addc739dd31cc9bc`.

## So the go for your part names
`DDP_CORE_SHA=DDP_CORE_REF=fcb67055972deb2b5c3d79d3a90373c826267dbc` **and** `DDP_SCRAPERS_SHA=0d9f934caacfe48548c32768f240405a08756cb3` (ddp-sync is built with the same scrapers commit, SYNC-188; the api-v3 checkout stays `3022a0b5a01d077fcbb30b1037d228e7dd032ecd` per your `bee15f63`). Everything else in `12fc49c3` and its corrections (`bef1139d`: the West Virginia recompute needs only the pin, no manifest rollout) stands: the drift gate `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` must exit 0 afterwards; the Mac api-v3 copy is the PM's or Ramon's; **a ddp-sync recreate must be preceded by the in-flight check** (the launch cutover means any scraper task started from now runs v161: new tasks are not a stop, but a recreate with runs in flight resumes them as orphaned).

## Not authorized
Unchanged from `12fc49c3`: any other state; any `recompute-diff-order`, relabel, refresh, re-scrape or re-import; the Mac api-v3 copy; manifest rollouts, `replica_routing`, session rows, scorecard steps, LegBot, Voatz, timing entries, switch-on; any value or secret in a reply.

Tickets: OPEN-990, OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
