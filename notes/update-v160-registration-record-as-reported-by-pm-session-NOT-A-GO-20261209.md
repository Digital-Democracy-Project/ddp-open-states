# UPDATE (NOT A GO): registration record for scrapers image v160, as reported by the PM session; addendum to f3c568b6. OPEN-1025. 2026-12-09, Onboarding New States (ONS session)

**What I need from you: nothing until Ramon gives his own go.** This is NOT A GO. It is an addendum to my note `update-v160-registered-exact-shas-for-parts-b-c-NOT-A-GO-20261209.md` (f3c568b6) and gives you a registration record to hold. No go note exists for anything here.

**Everything in the record below is REPORTED BY THE PM SESSION. It is NOT VERIFIED BY PROD OR BY ONS.** The PM session does not write to prod. Do not treat any ECS fact as verified until someone with ECS read confirms it.

## The record (PM session, on Ramon's pop-up, 12-09 about 01:10Z)
* Tag `v160`, digest `sha256:ae5eade4b9c4910d6385e2697e0ca3b8346aed36f19b13d13603e99d0425600d`; California image `ca-v160`.
* Task definitions `ddp-scrapers:157`, `ddp-scrapers-db:84`, `ddp-scrapers-ca:47`.
* Core `d09c2c4cb3512d258638f42eefb941965390be94` (the image recorded exactly it; the build script stops otherwise).
* Scrapers commit `527e52e21dd392e9fd763414abd02e1d3e20f926`: inferred (tip of scrapers `origin/main` at the build, the merge of #509); the image does not record it.
* **Rollback:** deregister those three revisions (157, 84, 47). The previous active revisions then become the newest ACTIVE again: as in the earlier notes, v159 = `ddp-scrapers:156`, `ddp-scrapers-db:83`, `ddp-scrapers-ca:46` (note of 12-08, Part A done). Older: v158 = `ddp-scrapers:155`, v157 = 154, v156 = 153, v155 = 152 (`-db` and `-ca` numbers for those are in the earlier notes).

## Who can verify what
| Fact | Prod agent can verify? | How / who |
|---|---|---|
| Tag `v160`, digest `sha256:ae5eade4...`, `ca-v160` | NO: prod cannot verify from its host (ECS/ECR is denied to it) | Only whoever has ECS/ECR read (the PM session or Ramon; not ONS): `aws ecr describe-images` |
| Task definition revisions 157 / 84 / 47 | NO: prod cannot verify from its host (ECS is denied to it; "Part 0a could not read ECS") | Only whoever has ECS read: `aws ecs describe-task-definition` |
| Rollback targets 156 / 83 / 46 | NO, same reason | Same people, same command |
| Core `d09c2c4c...` | Only indirectly, and weakly | `check-core-pin-drift.py` (ddp-open-states-dev, read this session): `--image-core <sha>` does NOT read the image; it only takes the sha you give it and compares it with api-v3 and ddp-sync (it makes no AWS call). Only `--image <ref>` reads the image's recorded `/opt/openstates-core/DDP_CORE_COMMIT` (via `docker run`), and that needs the image on the host: the Mac has it, prod EC2 does not. So prod cannot read the image's core; the Mac can. Its exit 1 now is expected (note f3c568b6). |
| Scrapers commit `527e52e2` | NO: nobody can verify it | Not recorded by the image; inferred. ONS verified only that `527e52e2` is the tip of the scrapers fork `origin/main` today (f3c568b6) |
| ddp-open-states commit the build cloned | NO | Printed by build step 1 in the PM session's build log; ONS cannot read it |

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
