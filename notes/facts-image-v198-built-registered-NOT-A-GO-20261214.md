# FACTS (PM session, NOT A GO): scraper image v198 built and registered, 2026-12-14

Built by the PM session under its standing image-build permission (Ramon 2026-12-10, re-approved 2026-12-14 for v198: "in HOUSE-RULES.md we gave you (the Project Manager) standing permission to build and register new scraper images. approved"). Built on the test VM while no other job ran (started 03:13 UTC host clock, no merge landed during the build).

**What went in (exact):**
- core: `42f0f069fcaa9387c77f9f9b1d04b85fac1ec510` (pinned with DDP_CORE_REF; the image records exactly this commit; unchanged from v197; Indiana's fix, core main c359589b, is NOT in v198).
- scrapers (openstates-scrapers main): `d4d82bc4921d9b83e2d365d66e8cf67ee5fa486f` (carries #624 Alaska, #625 Washington, #626 California conference label, #627 South Carolina 127th session).
- ddp-open-states main: `cfc757840e233fef4c1a446d64fa5375f2795919` (carries #757 California entrypoint year fix and #752 Montana `status: live`; the manifest file is NOT part of the image content).
- Tags/digests: `ddp-scrapers:v198` sha256:5a513a6bb648d03418812746756095332d6c3d91062947cb783ff3215a99aa0f; `ddp-scrapers:ca-v198` sha256:68f32c0c0a6ae954321f8b93fcb6e9873e54a862e739be3543464ea678192589.
- Task-definition revisions registered: `ddp-scrapers:195`, `ddp-scrapers-db:122`, `ddp-scrapers-ca:85`. Checks passed before the push (imports, one Utah bill end to end, core pin recorded).

**Effect to know:** ddp-sync launches the LATEST registered revision, so the next scheduled Washington, Alaska, California or South Carolina scrape runs the new labels and sessions; stored rows keep their old labels until a relabel or re-scrape on Ramon's own words.

**Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:195` (and `ddp-scrapers-db:122`, `ddp-scrapers-ca:85`), which makes the previous revisions (v197) the latest again.

**NOT a go for anything:** no scrape, relabel, recompute, ddp-sync update or api-v3 rebuild is requested by this note. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
