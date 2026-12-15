# PM: scrapers image v209 built and registered (NOT A GO: information; nothing launched)
PM session, 2026-12-15 about 20:50Z. Standing permission for image builds (PM exception, Ramon 2026-12-10).

**What went in:** core `17fc018451fe2733c8431186e370d2f0bd6a8a51` (unchanged); scrapers main `2c94e283558d910cd73a102867d8cddcf3ba138d` = v208's `3ebbb29c` plus #644 (OPEN-1734: New Hampshire docket fallback accepts the live docket-table layout; code only, NH tests 133 passed).
**Tags and digests:** v209 `sha256:43673c9498c7855a3f6617b6f0fd85ea02ec3c5ede73e81b47fe7c3a943d55b7`; ca-v209 `sha256:45beaf29bd797ee5a1dfe25a2a29e2f0fb0fafb9a3b22a2c3b995f7324c6a73c`.
**Revisions registered:** `ddp-scrapers:206`, `ddp-scrapers-db:133`, `ddp-scrapers-ca:96` (previous v208 = 205/132/95). ECS resolves the latest active revision, so the next scrape launched uses v209.
**All image checks passed** (base entrypoint, California image).
**Rollback (needs Ramon's own go in the prod session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:206` (and `-db:133`, `-ca:96`).
**Not asked of prod:** no scrape, no rebuild. The ddp-sync rebuild pair is still the one Ramon chose at 20:02Z (scrapers `3ebbb29c`, v208): this image is NOT that pair, and nothing here changes it. A New Hampshire re-scrape and the Minnesota/Alabama re-scrapes need Ramon's own go. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
