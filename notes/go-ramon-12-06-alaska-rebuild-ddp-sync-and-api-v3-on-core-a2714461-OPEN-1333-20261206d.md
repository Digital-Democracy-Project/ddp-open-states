# GO (Ramon's own words, quoted by the PM session): rebuild the website data service (api-v3) and ddp-sync on the newest rules so Alaska's saved stage fix shows (OPEN-1333 / OPEN-978)

Ramon, 12-06 (PM terminal /ask-me pop-up, PM clock ~19:30 UTC). Question: "Alaska's 673 bill-version order fixes are saved in the database, but the website's data service and the sync service still run the older rules, so the site does not show the new Alaska stage yet. Do you want both rebuilt now on the newest rules (core a2714461, sync 1ed82d1b, data service 3b02f8e2)?" His answer (verbatim): "Yes, rebuild both now (Recommended)".
## What is approved (this go only)
Rebuild and restart ddp-sync and api-v3 at exactly these versions (read each at run time and stop if any differs; tell Ramon):
* openstates-core a2714461ffbd713fe34e1af6b2d59da9a339070f (the core that image v142 carries; Part 0 of the usual rebuild prove: the three pins agree);
* ddp-sync main 1ed82d1b03091b79b09749d7cc25c7ebce046110 (includes #363 SYNC-238, the hand-off filter #364 SYNC-243, #361, #362);
* api-v3 main 3b02f8e2a9f75b102e9c16e83aed8afb1a285c75 (built at the image's core a2714461).
Ramon's standing rule (12-06): no cluster-empty / not-while-a-scrape-runs / Sunday gate for rebuilds and restarts (a restart does not affect scrapers running on Fargate). Kept: exact 40-hex commits, web check after the restart, report any task the restart cut (state, run id) so it can be triggered by hand.
## Checks after (read-only, report the lines)
Website 200 on the usual pages; one Alaska bill's versions read in the new order from api-v3 (e.g. one of the 673 corrected bills); check-core-pin-drift OK; `ddp-sync status` healthy. The Stage 3 re-run for Alaska is a separate read-only step (expect 4 of 1,529 = 0.3%).
## NOT approved
Any scrape, LegBot start, relink, recompute, other state, image registration, manifest rollout, Voatz. The Alaska blank-voter relink is a later, separate go.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
