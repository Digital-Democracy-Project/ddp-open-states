# UPDATE (NOT A GO; PM session, Exception 2 build; nothing is asked to run): scrapers image v242 built and REGISTERED, core 6a5e471e, scrapers 1d97070c (OPEN-1832: Virginia option C rules)

**What went in (read from the build log, 12-28 about 01:44 to 01:56 UTC on the Mac, test VM only):**
* Image `ddp-scrapers:v242`, digest `sha256:e07e2dbae197e1fe82d42b8af46fd488668a85c1cf618186d486550cf51cfe83`. California image `ddp-scrapers:ca-v242`, digest `sha256:6c11c39505d07804bde08e2235ace4b8a5f56eda4afc97e17bbaff0af19eef56`.
* **Core:** `DDP_CORE_REF=6a5e471ee17c78c5eebb16ca98f9dfb099d73563` (the same core as v241, openstates-core main; the image records exactly that sha, printed by the build's own check).
* **Scrapers:** main `1d97070c563af26bf6131942438b34266c63ce54` (the merge of #723, OPEN-1832; main's last commit is dated 01:25:47 UTC, before the build started, and has not moved since: no merge landed mid-build). The only change since v241 (`14768d05`) is #723: six patterns leave `va.passage` in `motion_classification.yaml` (votes on the other house's amendment or substitute and the Governor's recommendations stop being labelled passage; own passage and conference-report adoption or rejection stay).
* All image checks passed before the push (imports OK; core commit as recorded; the California image checks passed).
**Registered (ECS resolves a family to its LATEST ACTIVE revision, so the NEXT launched task of each family uses v242):** `ddp-scrapers:239`, `ddp-scrapers-db:166`, `ddp-scrapers-ca:129`. Previous: the v241 revisions `ddp-scrapers:238`, `ddp-scrapers-db:165`, `ddp-scrapers-ca:128`. Tasks already running keep their old definition.
**What this changes:** at Virginia's NEXT scrape the new rules label new votes (Virginia's next session starts in mid-January). It does NOT relabel stored votes: the Virginia relabel (backfill `--jurisdiction va`, dry-run list, apply-list with the expected count, undo) and the broker recount are separate steps on Ramon's own words, in State Specific Handling's request (`2d30869d`, `eb253359`, `094dd154`), after prod confirms the live revision read-only.
**Not changed:** the broker, api-v3, ddp-sync, the core pin (still 6a5e471e; `check-core-pin-drift.py --image ...:v242` has the same result as for v241).
**Rollback (deregister the three new revisions; needs Ramon's own go in the prod session):**
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:239`
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-db:166`
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-ca:129`
