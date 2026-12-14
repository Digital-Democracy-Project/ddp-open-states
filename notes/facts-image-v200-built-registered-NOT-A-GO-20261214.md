# FACTS (PM session, NOT A GO): scraper image v200 built and registered, 2026-12-14

Built by the PM session under its standing image-build permission (Ramon 2026-12-10), and for THIS image on his own words (/go pop-up 2026-12-14 ~04:00 UTC: "Yes: build v200, then one full run (Recommended)", for the Wyoming 2027 session). Built on the test VM while no other job ran; no merge landed during the build (the three upstream heads were identical before and after).

**What went in (exact):**
- core: `c359589badba4769f476cd6f0d5df70edba53c30` (unchanged from v199).
- scrapers (openstates-scrapers main): `91e823d5d84a6e1c7776e63987303ddb45c94bf8`: v199's content plus #629 (Wyoming 2027 session row active, OPEN-1692).
- ddp-open-states main: `cfc757840e233fef4c1a446d64fa5375f2795919` (unchanged).
- Tags/digests: `ddp-scrapers:v200` sha256:0c92085bcbd22d115a0c72f1ff0cffe874342f21b4b062ae3a8ecca43ae843f1; `ddp-scrapers:ca-v200` sha256:1b347e97a99de94ab554416ac2061e11be19fc55f564684def3f85b978db6a79.
- Task-definition revisions registered: `ddp-scrapers:197`, `ddp-scrapers-db:124`, `ddp-scrapers-ca:87`. Checks passed before the push (imports, one Utah bill end to end, core pin recorded).

**Effect to know:** ddp-sync launches the LATEST registered revision, so every scrape from now on runs this image; Wyoming now includes the 2027 session. **Wyoming has ONE shared watermark: the FIRST Wyoming run after this image must be FULL (`full=true`)**, then all 53 numbered 2027 bills must be stored (see the Wyoming go note `3071c69b`); do it before the next scheduled Wyoming run (Sunday 2026-12-20 02:00 UTC), whose incremental pass could skip older 2027 bills.

**Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:197` (and `ddp-scrapers-db:124`, `ddp-scrapers-ca:87`), which makes v199's revisions the latest again.

**NOT a go for anything:** no scrape, relabel, recompute, core pin update or restart is requested by this note. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
