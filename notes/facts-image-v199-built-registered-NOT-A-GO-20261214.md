# FACTS (PM session, NOT A GO): scraper image v199 built and registered, 2026-12-14

Built by the PM session under its standing image-build permission (Ramon 2026-12-10; re-confirmed 2026-12-14 for v198: "in HOUSE-RULES.md we gave you (the Project Manager) standing permission to build and register new scraper images. approved"). Built on the test VM while no other job ran (started 03:22 UTC host clock; no merge landed during the build; the three upstream heads were identical before and after).

**What went in (exact):**
- core: `c359589badba4769f476cd6f0d5df70edba53c30` (pinned with DDP_CORE_REF; the image records exactly this commit): carries #313 (Indiana: each file compared with the closest earlier print, OPEN-1690). NOT the v198 core (42f0f069).
- scrapers (openstates-scrapers main): `68568b4f3b830a67409f7a5afb8262742a846438`: v198's content plus #628 (Indiana vote `dedupe_key`, OPEN-1515).
- ddp-open-states main: `cfc757840e233fef4c1a446d64fa5375f2795919` (unchanged from v198).
- Tags/digests: `ddp-scrapers:v199` sha256:aba11931fa1360a762e6b0d068a75cc5d248e47279724a6766c9576326b13e55; `ddp-scrapers:ca-v199` sha256:b05f2e4b746e464551e5c23ba220db28dc8e3d530e84eb3d0ba2d6f3da788942.
- Task-definition revisions registered: `ddp-scrapers:196`, `ddp-scrapers-db:123`, `ddp-scrapers-ca:85+1 = 86`. Checks passed before the push (imports, one Utah bill end to end, core pin recorded).

**Effect to know:** ddp-sync launches the LATEST registered revision, so the next scheduled scrape of ANY state runs core c359589b and the new Indiana vote keys: an Indiana re-scrape would give every vote a new id (the first re-scrape after this image) and Indiana's archiver pairs new/retried documents by print from now on; stored comparisons only change with `recompute-diff-order in` (a separate go). The api-v3 and ddp-sync core pins are still core 694e1c03 / 42f0f069 until Ramon's own go updates them (the build script notes: DDP_CORE_SHA for ddp-sync and api-v3).

**Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:196` (and `ddp-scrapers-db:123`, `ddp-scrapers-ca:86`), which makes v198's revisions the latest again.

**NOT a go for anything:** no scrape, relabel, recompute, core pin update, ddp-sync update or api-v3 rebuild is requested by this note. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
