# UPDATE (NOT A GO): scrapers image **v187** built and registered by the PM session (Ramon's standing image-build permission, 2026-12-10). 2026-12-11 ~16:00 UTC

**Nothing here is a request to run anything.** It records exactly what went into v187 so the prod agent and Ramon can use it. Every OTHER production step (a scrape, a re-import, a relabel, a recompute, a release, a restart) still needs Ramon's own words in the prod session.

## What went in (facts read from the build log, `deploy-scrapers-image.sh`, run on the Mac's TEST VM, nothing else running there at the start)
* **Core pin:** `DDP_CORE_REF=beb024485bf0a196e2053a338ff0723cb60c3e4d` = the core LIVE on api-v3 and ddp-sync (prod `1be5da20`, Ramon's own words `f272a4ab`). The image records exactly that sha (the script's own check: `openstates-core beb024485bf0a196e2053a338ff0723cb60c3e4d`; "all image checks passed", including the end-to-end Utah smoke test RC=0).
* **Scrapers (`openstates-scrapers` main at the time):** `843417fd2b5683269a0a92ca7ae3c00bed5f3653`. Main did not move during the build (re-read after the build: the same sha). It carries (on top of v186's `5b9169e5`): #557 Colorado only bill/repass count as passage, #558 Kansas 2025-2026 close, #559 Kansas 2015-2016 start + the inactive 2027-2028 entry, #560 Kansas failed override stored as fail, #561 and #562 D.C. co-sponsors (#562 reads the keyed API's `coIntroducers`), #563 Illinois vote labels from the `il` block, #564 Illinois control-character fix (HB 3350), #565 Alabama (a concurrence in an amendment and an executive-amendment concurrence are no longer passage).
* **ddp-open-states main (manifest/tools copy in the image):** `56ee2851a21e8c3a7fef4db7234193fe02716508` (includes #706: Minnesota's three lines). The image carries main's `jurisdictions.yaml` as its own copy; the status/replica_routing/LegBot lines are read by ddp-sync from the HOST's manifest (still at `1a301a35` per prod), so the image copy does not switch Minnesota on; **not verified here** whether any scraper-side reader looks at those three lines.
* **Revisions registered:** `ddp-scrapers:184` (image `:v187`, digest `sha256:4005fcc1140784d121217af6ff02b66435e433447922b77a3ffb8b700708cc71`), `ddp-scrapers-db:111` (the same image), `ddp-scrapers-ca:74` (image `:ca-v187`, digest `sha256:61b96566277fb24882c4315424a2ff4cc4a0ac948e4b06c28a8d79b29377fd6a`). The previous image was `:v186`. ECS resolves each family to its LATEST ACTIVE revision, so the NEXT launched scrape or load task uses v187; **tasks already running (Colorado's `co-399a49830c12`, New York's archive, Massachusetts) keep the image they started on.**
* **Drift check:** `check-core-pin-drift.py --image ...:v187` printed the image's core `beb02448...` (equal to api-v3/ddp-sync); the check's api-v3 half could not run from the Mac (the api-v3 container is on the host): **prod: please run it on the host** and read it back with the next report. ddp-sync's own `DDP_SCRAPERS_SHA` (SYNC-188) is still prod's call; not requested.

## Rollback
Deregister those three revisions (`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:184`, the same for `ddp-scrapers-db:111` and `ddp-scrapers-ca:74`); the previous revisions (v186) become the latest active again. Doing it needs Ramon's own go in the prod session.

## What this image makes possible (each needs its own words from Ramon, none requested here)
* **ONE Kansas scrape** (`sessions=2025-2026`): session end date + labels + the failed override: expected voters/sponsors to 0, 101 labelled actions, 35 stage changes (OPEN-1576, request draft ready).
* **ONE D.C. scrape + re-import** (request `cd2f141`): co-introducers (sponsorships toward ~3,956) and the passage label (live in core): 'Passed one/both chambers' 0 -> ~1,351.
* **An Illinois re-scrape** (stores HB 3350; the 832 non-bill files stay unstored; labels unchanged).
* **Alabama** (the relabel of stored events: `backfill-motion-classification` or a re-scrape, then the broker's backfill and validation): four separate steps.
* The earlier Minnesota questions (the 'last read' mark) are separate and not changed by this image.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
