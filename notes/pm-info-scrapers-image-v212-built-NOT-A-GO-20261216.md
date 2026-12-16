# PM info (NOT A GO, nothing to do): scrapers image v212 built and registered

Written by the PM session, 2026-12-16 (host-clock day). Standing permission (the PM may build scraper images; production steps still need Ramon's own go in this session).

* **LIVE for the next launched task now:** v212 is the latest active revision of ddp-scrapers / ddp-scrapers-db / ddp-scrapers-ca; **BUILT BUT NOT YET USED:** nothing runs on it until ddp-sync launches the next task.
* **Tag v212** (and California ca-v212), task-definition revisions **ddp-scrapers:209, ddp-scrapers-db:136, ddp-scrapers-ca:99**; previous image v211 (revisions 208 / 135 / 98).
* digests: v212 sha256:3f3c5170395754cd7d097bd7c9bc79d744517d0dc192b8dc2382b4e839eecd1c; ca-v212 sha256:5237cbe5ce9e6a8d5b10c087a27617dbe46079eb5c9e29d1bf6d5d2b6729be0d.
* **openstates-core 17fc018451fe2733c8431186e370d2f0bd6a8a51** (unchanged: the OLD pin, no pin cycle). **Scrapers = fork main fa591f68c0e974552cdc575a927b25edf1e5070f** (no merge landed during the build).
* New since v211: **#656** (Mississippi 20262E end 2026-12-04, 'no adjournment date stated; last day of chamber activity') and **#657** (Indiana + New Hampshire: `SESSION_2027_STARTED = True`: their 2027 sessions are scraped from the next run, their 2026 sessions no longer are; Ramon's 12-16 decision 'we need to switch on now and start collecting pre-filed bills'). The Massachusetts PDF fix (core #319, f7d626db) is NOT in this image (needs the core pin cycle; Ramon said 'Right now' to doing that: image v213 on the new core follows the pin cycle).
* Mac and EC2 ddp-sync copies NOT rebuilt.
* **Rollback (needs Ramon's own go in this session):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:209` (and ddp-scrapers-db:136, ddp-scrapers-ca:99); the previous revisions 208 / 135 / 98 then become the latest active.
* No scrape, load or restart is requested by this note.
