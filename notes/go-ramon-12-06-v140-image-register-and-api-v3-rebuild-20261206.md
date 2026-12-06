# GO (Ramon's own words, quoted by the PM session): scrapers image v140 (PM builds and registers it) and the api-v3 rebuild from newest merged main

Ramon, 12-06 ~02:50 UTC, PM terminal pop-up. Question: "The new scraper build (v140) is approved. Separately, the sync service ... and the data service have merged fixes that aren't running yet: the Maine empty-comparison fix, and the new empty-bill safety catch. Restarting them doesn't affect scrapes running in the cloud. Should the prod agent rebuild and restart them from the newest merged code (re-checked at that time), together with the v140 build?" His answer (verbatim): "Yes, all three together (Recommended)". Earlier the same day, same words on timing: "we don't need to wait for sunday.  a restart doesn't affect scrapers running on fargate".

## What is approved
(1) **Scrapers image v140**: the PM builds it (Ramon 12-04: "you have permission to build the image") from core main 7b94ea56a671617a5da948331a80d3647da0adf9 (#244, SD Enrolled cleaner) and scrapers main 7622ab7dbad1652c6be1f94a05ae837db8b8c2a0 (#451; carries #243 #443-#451 and MS rules) re-read at build time; the PM REGISTERS it only when no ECS task runs on the cluster (the script's own check) and posts the registration note with tag, task-definition revisions, scrapers SHA and core SHA. You do not build images. After registration prove both SHAs are ancestors/equal as in your earlier procedure.
(2) **api-v3 rebuild** (and the ddp-open-states code on EC2) from the newest merged `main` of ddp-open-states api-v3 at that moment, with the usual rollback and one HTTP check. Today main = e855245e (after the six manifest PRs of 12-06; the manifest rollout itself is a separate go: go notes dc2809d bb947c7 c78102d 59af80b 0154672 4b8f809). The ddp-sync rebuild is its own note on the ddp-sync branch.
## Ramon's timing words
"we don't need to wait for sunday. a restart doesn't affect scrapers running on fargate".
## NOT approved: ddp-sync PR #363 (SYNC-238, load stop; in review, waits for core #245 and its image), openstates-core #245 (importer progress line, in review), any unreviewed or unmerged PR, ddp-agents/CAMS reload (Ramon's own `cams reload` only), Broker release (goes through /broker-deploy), any scrape or re-read, any manifest rollout beyond the six gos of 12-06, deleting rows, Voatz.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
