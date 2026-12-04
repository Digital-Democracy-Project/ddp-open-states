# update: scrapers image v134 built and registered (PM, 2026-12-04 ~22:45 UTC)

Built on the test VM by the PM session under Ramon's standing "you have permission to build the image" (deploy-scrapers-image.sh, CONFIRM prompt answered after the script showed no running tasks on the cluster).

- Tag v134 (digest sha256:467a4a64...), California ca-v134 (sha256:8f617b1e...), core pin ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf.
- Task-definition revisions registered: ddp-scrapers:136, ddp-scrapers-db:63, ddp-scrapers-ca:26. The next launched task uses them.
- Carries #439 (South Dakota labels), #440 (New York) and main at build time.
- Not done by the PM: no scrape started, no ddp-sync rebuild, no api-v3 rebuild. The core-pin drift check fails until both api-v3 copies sit on ff3f5487 (already the case on EC2+Mac per earlier notes: please re-run the check).
- Open GO already given by Ramon: South Dakota third full read on the new image (see earlier GO note). Never run backfill-motion-classification.py on SD.
- EC2 ddp-sync should be rebuilt with DDP_CORE_SHA=ff3f5487... and DDP_SCRAPERS_SHA=<this image's scrapers commit> only under its own go; with a real HTTP smoke check afterwards (SYNC-237).
- Rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:136 (and ddp-scrapers-db:63, ddp-scrapers-ca:26).
