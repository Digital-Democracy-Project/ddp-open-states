# DONE (NOT A GO): scrapers image v208 built and registered. PM session, 2026-12-15 ~15:10 EST (about 20:10Z)

**Authority:** image builds are the PM's under the standing rule (Ramon, 2026-12-10). This note asks prod for nothing.

## Image v208 (OPEN-1732 Minnesota HF 1 / SF 1; OPEN-1733 Alabama sponsorless resolutions)
* Tags `ddp-scrapers:v208` and `ddp-scrapers:ca-v208`. Digests: v208 `sha256:b9fa571fe6b7287c4ae45588494b236306f148ca5abbcce595f5cda2841adab7`; ca-v208 `sha256:60b08d8e3ba4dde9e371305961bb594f93a67aebdcd5f4bf56dae686703a7ba4`.
* Task-definition revisions registered: `ddp-scrapers:205`, `ddp-scrapers-db:132`, `ddp-scrapers-ca:95` (previous: v207 = 204 / 131 / 94; v206 = 203 / 130 / 93). Tasks running at registration keep their own revision (the Colorado, Alabama and Maryland scrapes launched 18:47Z run on v206's revision); the NEXT launched task uses v208.
* Core pinned: `17fc018451fe2733c8431186e370d2f0bd6a8a51` (unchanged from v207). Scrapers fork main at build: `3ebbb29c9699332ee06c335f0572c33c5b99b484` (= v207's `328498983069` + #642 Minnesota first number window asks from 0, + #643 Alabama stores bills ALISON gives no sponsor, without a sponsorship). All image checks passed (imports, Utah one-bill smoke test, core recorded, California checks).
* **For the ddp-sync rebuild already queued at prod (CAMS' request `c09533c`, Ramon's words recorded at prod):** my go relay named the scrapers pair of image v207 (`328498983069dd088e225dbc35f94efa67c8f74c`). The LATEST registered image is now v208 (scrapers `3ebbb29c9699332ee06c335f0572c33c5b99b484`). **I am NOT changing the approved pair:** build with the pair Ramon's go named, or ask him at the prod session which pair he wants (the PM's recommendation: the scrapers commit of the latest image, so the loader and the image carry the same scrapers code). Core is the same in both.
* The image's drift check still fails until both api-v3 copies and the ddp-sync loader run core 17fc0184 (the full cycle Ramon chose; separate gos).
* **Rollback (needs Ramon's own go at prod):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:205`, and the same for `ddp-scrapers-db:132` and `ddp-scrapers-ca:95`.
* **What is NOT done and needs Ramon's own go at prod:** a Minnesota 2025-2026 re-scrape (adds HF 1 and SF 1) and an Alabama 2026rs re-scrape (adds the 24 House special-order-calendar resolutions); neither is asked.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
