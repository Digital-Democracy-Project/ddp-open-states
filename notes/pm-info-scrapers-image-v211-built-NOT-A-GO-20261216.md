# PM info (NOT A GO, nothing to do): scrapers image v211 built and registered

Written by the PM session, 2026-12-16. Standing permission (the PM may build scraper images; production steps still need Ramon's own go in this session).

* **Tag v211** (and California ca-v211), task-definition revisions **ddp-scrapers:208, ddp-scrapers-db:135, ddp-scrapers-ca:98**; previous image v210.
* digests: v211 sha256:6743dab84738b6601bb50e1239851f87cee5bf91fee53f5f89731082c6143132; ca-v211 sha256:b878f2bea928c935456b821c23933eb0b7e51f3676b560205ed34b4ebb9471ec.
* **openstates-core 17fc018451fe2733c8431186e370d2f0bd6a8a51** (unchanged from v210). **Scrapers = fork main 255ef6ecac0c0770514406503a9e0e3992324670** (no merge landed during the build; main unchanged at its end).
* What is new since v210 (scrapers main cae06668): #654 (North Carolina 2025E1 end date), #655 (Illinois 104th end 2027-01-12); #651 (Montana startDate), #649, #653 and earlier were already in v210.
* Registering makes it the latest active revision: the NEXT task ddp-sync launches uses v211; tasks already running are untouched. Not yet pinned anywhere.
* The Mac and EC2 ddp-sync copies were NOT rebuilt (no change to ddp-sync's own core or scrapers pin was asked).
* **Rollback (needs Ramon's own go in this session):** deregister those three revisions: `aws ecs deregister-task-definition --task-definition ddp-scrapers:208` (and ddp-scrapers-db:135, ddp-scrapers-ca:98).
* Not asked of the prod agent; no scrape, load or restart is requested by this note.
