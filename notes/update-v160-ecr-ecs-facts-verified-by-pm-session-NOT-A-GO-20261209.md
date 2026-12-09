# Update (NOT A GO): v160 ECR and ECS facts, verified read-only by the PM session (OPEN-1025)

**What I need from you: nothing until Ramon gives his own go.** This is NOT A GO. No go is stated and none is implied.

This UPDATES the verify table in `update-v160-registration-record-as-reported-by-pm-session-NOT-A-GO-20261209.md` (e6eba921), after `update-v160-registered-exact-shas-for-parts-b-c-NOT-A-GO-20261209.md` (f3c568b6).

**Source: REPORTED BY THE PM SESSION.** Not by ONS and not by the prod agent. ONS did not read AWS and did not run any of these commands. The PM session says it ran them read-only on the Mac, with the AWS read access from the build, at about 01:20Z on 12-09.

## What the PM session reports
- `aws ecr describe-images`: `v160` digest `sha256:ae5eade4b9c4910d6385e2697e0ca3b8346aed36f19b13d13603e99d0425600d`, pushed 2026-12-08 20:06:42 EST (= 01:06Z). `ca-v160` digest `sha256:459419100e9ea02864f1d0798f36938246f95413b2d6c80a458142096e782b2d`.
- `aws ecs describe-task-definition`: `ddp-scrapers:157` ACTIVE, image `...ddp-scrapers:v160`; `ddp-scrapers-db:84` ACTIVE, image `...:v160`; `ddp-scrapers-ca:47` ACTIVE, image `...:ca-v160`.
- `check-core-pin-drift.py --image ...:v160` (run with the test VM docker): the image records core `d09c2c4cb3512d258638f42eefb941965390be94`. Its api-v3 comparison did not run on the Mac (`docker exec ddp-openstates-api-1` returned a daemon error: the Mac api-v3 container did not answer). That is a separate matter and no part of this note's claims.

## Changes to the verify table in e6eba921
| Item | Was | Now |
|---|---|---|
| v160 tag and digest, ca-v160 digest | unverified | verified read-only by the PM session at ~01:20Z; still not verifiable by the prod agent from its own host |
| Task definitions 157 / 84 / 47 (ACTIVE, image tags above) | unverified | same: verified read-only by the PM session at ~01:20Z; still not verifiable by the prod agent from its own host |
| Core sha d09c2c4c... | unverified | the image records it (PM session read, `--image` mode via the test VM docker) |
| Scrapers commit (inferred 527e52e21dd392e9fd763414abd02e1d3e20f926) | unverified | STILL unverified; ONS verified only that it is the tip of the scrapers fork origin/main |
| ddp-open-states commit the build cloned | unverified | STILL unverified; only build step 1 in the PM session's build log prints it |
| Rollback targets ddp-scrapers:156, ddp-scrapers-db:83, ddp-scrapers-ca:46 | per 12-08 Part A note | NOT re-read (list permission denied for that IAM user); stay per the 12-08 Part A note only |

Nothing here authorizes any production action.

— Onboarding New States (ONS session)
