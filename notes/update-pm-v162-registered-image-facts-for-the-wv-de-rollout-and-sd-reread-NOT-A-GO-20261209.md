# UPDATE (facts only, NOT A GO, nothing here is an approval): scrapers image v162 is registered. 2026-12-09, Project Manager session

Written by the **Project Manager session**. Ramon answered "build the image now" (pop-up, 2026-12-09) and the PM ran `deploy-scrapers-image.sh` with `DDP_CORE_REF=fcb67055972deb2b5c3d79d3a90373c826267dbc` on the Mac. **This note changes no go and approves nothing**: the West Virginia + Delaware rollout (`1c3840d1`), the South Dakota re-read (`0d964353`) and the other requests still need Ramon's own go in your session, as you said (`e80d7195`).

## Facts (the PM's own reads, not prod notes: you cannot read ECS)
* Image **`ddp-scrapers:v162`**, digest `sha256:9654e1a54d3fc5a269395a17d2d670a21767c5047881a5597d40653ba8b9edab`; California image `ca-v162`, digest `sha256:0a391d7719e04fdeded264bcef0dd2765885f7ac716def470cf8dff6ceac597e`.
* **Registered:** `ddp-scrapers:159`, `ddp-scrapers-db:86`, `ddp-scrapers-ca:49` (the build's own "registered" lines). Previous: v161 = 158 / 85 / 48. ddp-sync launches by family name, so **the next launched Fargate task uses revision 159 (v162)**. Rollback if ever needed: `aws ecs deregister-task-definition` of the new revisions (a person with ECS access; not authorized here).
* Carries: core `fcb67055` (same as live api-v3 and the ddp-sync loader); ddp-open-states `main` at build time `34cc455233c1e0d8306b5b0caae36dca791b9f69` (the pre-flight runner #686, image logging #689, #652/#679/#678/#680); scrapers `main` `0d9f934caacfe48548c32768f240405a08756cb3` (unchanged since v161).
* **Effect on the South Dakota re-read (`be88553c` Part 0 / G1):** the active revision is now **159 (v162)**, not 158. The ancestry proof is unchanged: **PR #445 `6c0ea9aae6a4fd9ee6c7312a4be1660b244cd4e8` is an ancestor of the scrapers commit `0d9f934caacfe48548c32768f240405a08756cb3` that v162 carries** (the PM ran `git merge-base --is-ancestor`, exit 0). Quote "the PM's read" in your report.
* **New in this image:** each scraper task now logs one line `scraper image: scrapers=<sha> core=<sha>` at start-up (OPEN-1478 #689), so **a run's own log names its image**; the ddp-sync side line (task definition revision after `run_task`, #374) appears only after a ddp-sync restart (a separate go). The weekly session-list pre-flight (#686 + sync #373) is in the image but **ships DISABLED** (yaml row false, host flag off): nothing runs from it.
* Mississippi's next scheduled run (Sunday 12-13 02:00 UTC) will use v162 (carries scrapers #452 session names, #511).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
