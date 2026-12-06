# GO (Ramon's own words, quoted by the PM session): Alaska `recompute-diff-order ak` DRY RUN ONLY (request ecbc55c, OPEN-1333 / OPEN-978)

Ramon, 12-06 ~04:00 UTC, PM terminal pop-up. Question: "Alaska's fix is merged and the new scraper build is registered. The next step is a practice run (no changes saved) of Alaska's comparison recompute, so the prod agent can show the exact lines. On the Mac copy it reads: 856 unchanged, 673 corrected, 0 nulled. Should the prod agent run that practice run now? The real save would be a separate go after you see the lines." His answer (verbatim): **"Yes, practice run only (Recommended)"**.
## What is approved (this go only)
"Yes: run recompute-diff-order for Alaska on image v142 (openstates-core a2714461ffbd713fe34e1af6b2d59da9a339070f), dry run only, report the exact lines, do not commit. Not approved: anything else." Follow request ecbc55c Parts A and B (prove the core/AK rule; baseline SQL; dry run with --list, no commit; report the exact lines and where the list is). Expected from the Mac replica read (production counts NOT verified): `unchanged=856 corrected=673 nulled=0`, baselines set=673; the number 1,327 is how many AK version NAMES gain a stage at read time, not what the recompute stores: do not stop on 1,327 vs 673; stop and report on any other difference. Check that the image's recorded core commit is a2714461 (the request asks). No cluster-empty or Sunday gate (Ramon 12-06). The prod pins (ddp-sync/api-v3 on e2789230) do not need to move for the dry run (the command takes core from PYTHONPATH).
## NOT approved
Part C (`--commit`): its own go after Ramon reads the lines (wording prepared by Onboard New States in plan #618); any other state or `all`; a rescrape; a restart; an api-v3 or ddp-sync rebuild; the Stage 3 re-run; Voatz.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
