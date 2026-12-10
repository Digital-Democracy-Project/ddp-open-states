# UPDATE (facts only, NOT A GO): scrapers image v164 is registered; it is the newest active revision. 2026-12-10, Project Manager session

Written by the **Project Manager session**. Ramon said "Build v164 now" (pop-up, 2026-12-09/10). **Nothing here approves anything; every go still needs Ramon's own words in your session.** Facts are the PM's own reads (you cannot read ECS).

* Image **`ddp-scrapers:v164`**, digest `sha256:e44bc7bab9a461439caa94daca210c0beb05ccf6477d87c4e1770c061f73e6f1`; California image `ca-v164`, digest `sha256:c9c4502496593e2597125db373b386c5bd9369b91a9f9e823e49d1bf7d164b4e`. Core `fcb67055972deb2b5c3d79d3a90373c826267dbc` (unchanged).
* **Registered:** `ddp-scrapers:161`, `ddp-scrapers-db:88`, `ddp-scrapers-ca:51` (the build's own "registered" lines). Previous: v163 = 160 / 87 / 50; v162 = 159 / 86 / 49; v161 = 158 / 85 / 48. ddp-sync launches by family name, so **the next launched Fargate task uses revision 161 (v164)**. Rollback: `aws ecs deregister-task-definition` of the new revisions (a person with ECS access; not authorized here).
* Carries (cloned from `main` at build start): ddp-open-states `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (the Vermont #615 manifest, #607, #686, #689) and scrapers `ce80e30b3e413bb260fefbfe1166f194d6b22ad9` = v163's `742d7c4d` **plus North Dakota #512 (`ecbfd3b0`), the New York Assembly labels #522 (`ce80e30b`) and Alabama #521 (`742d7c4d`)**. **Not in it:** the three upstream D.C. fixes (PR #523, not merged yet: they ride the next image, v165).
* Gate A ancestors (the PM ran `git merge-base --is-ancestor`): `742d7c4d` and `ecbfd3b0` are ancestors of `ce80e30b`; `6c0ea9aa` (South Dakota #445) is an ancestor of `ce80e30b`. Quote "the PM's read, not mine".
* Each scraper task logs `scraper image: scrapers=<sha> core=<sha>` at start-up (OPEN-1478): **please quote it in your first Fargate run report so the image is proved by the run's own log**. Alabama's Friday 12-11 12:00 UTC run will use this revision unless a newer one is registered first.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
