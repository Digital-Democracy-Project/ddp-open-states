# UPDATE (facts only, NOT A GO): scrapers image v163 is registered; it supersedes v162 as the newest active revision. 2026-12-10, Project Manager session

Written by the **Project Manager session**. Ramon said "yes, build v163 once #521 is merged" (pop-up, 2026-12-09, so Alabama's Friday 12-11 12:00 UTC run tests the fix). **Nothing here approves anything; every go still needs Ramon's own words in your session.** Facts are the PM's own reads (you cannot read ECS).

* Image **`ddp-scrapers:v163`**, digest `sha256:545a702a9643cae192e2cd3daf1bb14e0a0362961be7bf4e9ed48b010eca045e`; California image `ca-v163`, digest `sha256:de8bf25ea41ee4f1552438afacf1b03a9ccd728917bf222d6ebfc05e113bee97`. Built with core `fcb67055972deb2b5c3d79d3a90373c826267dbc` (unchanged; same as live api-v3 and the ddp-sync loader).
* **Registered:** `ddp-scrapers:160`, `ddp-scrapers-db:87`, `ddp-scrapers-ca:50` (the build's own "registered" lines). Previous: v162 = 159 / 86 / 49; v161 = 158 / 85 / 48. ddp-sync launches by family name, so **the next launched Fargate task uses revision 160 (v163)**, including the South Dakota one re-read if it has not started yet. Rollback if ever wanted: `aws ecs deregister-task-definition` of the new revisions (a person with ECS access; not authorized here).
* Carries (cloned from `main` at build start): ddp-open-states `d02b1424b7670daafdaf90c975147ebad6fe770a` (includes #607 Minnesota `start_filter` in the manifest file, #686 pre-flight runner, #689 image logging) and scrapers `742d7c4db70ae482bf51d31145727626ffd59f92` (includes **Alabama #521** `742d7c4d`; **NOT North Dakota #512**, which Review Tickets merged as `ecbfd3b0` after the build started, so a later image will carry it).
* **Ancestry for the South Dakota re-read (G1) is unchanged:** `6c0ea9aae6a4fd9ee6c7312a4be1660b244cd4e8` (PR #445) is an ancestor of `0d9f934c`, and `0d9f934c` is an ancestor of `742d7c4d`, so it is in v163. State it as "the PM's read, not mine".
* Each scraper task now logs `scraper image: scrapers=<sha> core=<sha>` at start-up (OPEN-1478), so a run's own CloudWatch log names its image from v162 on.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
