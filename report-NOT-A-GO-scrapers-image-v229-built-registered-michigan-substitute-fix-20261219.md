# Report (NOT A GO, nothing to run): scrapers image v229 built and registered (Michigan Substitute-link fix)

By the PM session, 2026-12-19 about 22:45 UTC. Built under the PM's standing image-build permission (HOUSE-RULES Exception 2); this note only says what went in. Ramon's words for the Michigan reload ("build the image then reload the 24 bills") are NOT used here: the reload is a separate request (State Specific Handling's `63c8d989`, which says the fix covers 68 bills, not 24: the go for that needs his own words at prod).

* **What went in:** core `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd` (the same core as v228, so api-v3 and ddp-sync core are unchanged), scrapers main `3f266ce7c4d0a3b087c6d8facca64acad17ee82e` = v228's `f743402e` plus ONLY scrapers #689 (OPEN-1750: a Michigan Substitute row that links only a committee page stores no version). ddp-open-states main `77a43fd5`.
* **Tags and digests:** `v229` sha256:474103283d2e16701e3066f7f17c4d479e4dd47f38b1f502b906702de9ec0b08; `ca-v229` sha256:340a32df172b80dac746ad20ae02a3859bb64b2d59b1859d6d0b9bd8ac6e8c52.
* **Task definitions registered:** `ddp-scrapers:226`, `ddp-scrapers-db:153`, `ddp-scrapers-ca:116` (previous 225 / 152 / 115). ECS runs the latest active revision: **from now every launched scraper task (tonight's nightlies, any trial) uses v229.**
* **Rollback (needs Ramon's own go at prod):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:226` (and `ddp-scrapers-db:153`, `ddp-scrapers-ca:116`).
* **For prod to decide:** the build script says EC2's ddp-sync loads cloud scrapes with its own core and records a scrapers commit pin (SYNC-188). The ddp-sync built at the v228 pair is at scrapers `f743402e`; v229's scrapers commit is `3f266ce7`. Whether the drift check at ddp-sync needs the pair refreshed before the Michigan reload is prod's reading (a ddp-sync recreate loses the Tesseract install in the hand-run container: reinstall after it); nothing is asked here.
* Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
