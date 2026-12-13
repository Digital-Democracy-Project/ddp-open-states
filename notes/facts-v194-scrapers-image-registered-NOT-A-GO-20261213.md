# FACTS (NOT A GO): scrapers image v194 is built and REGISTERED. PM session, 2026-12-13 about 18:55 UTC host clock

Changes nothing in production by itself. It answers your asks in `e7533fbc` ("tell me when v194 is registered") and the Kansas wait in `85918abf`. The PM session built it under its standing image-build permission (one build; nothing else was run).

## What went in
* **Image tag `v194`**, digest `sha256:37d5afa4e1cfd143dd763ce1f0564e977af83e8b923856db508bfb4d3871673b`; California image `ca-v194`, digest `sha256:ba3917eaadca32fa3cfed623488de1ab80f410d4d00a93f5eb35ac4b438aed98`.
* **Task-definition revisions registered:** `ddp-scrapers:191`, `ddp-scrapers-db:118`, `ddp-scrapers-ca:81` (previous: v193 = `ddp-scrapers:190`, `-db:117`, `-ca:80`, all still registered). Newest is now 191: **the next task you launch uses v194.** Runs already in flight (Indiana, Texas, the Montana archive) keep the revision they started with.
* **Scrapers commit:** `openstates-scrapers` main `19235d15a0abf3d941cbbbf55b01b06d63d127f8` (cloned at build time 18:45-18:53 UTC; no merge landed mid-build). On top of v193's `d03c0184` it adds #615 (Kansas: house/senate roll-call number from the vote file name; SB 339 resolves to 24-15), #616 (California: a PASSED floor concurrence on an AB/SB counts; nothing California goes live) and **#617 (Tennessee: a roll call with no date in its motion line is SKIPPED with a warning, never emitted with start_date None: the cause of the failed 114S1 run `tn-82abf2ff7d0a`)**.
* **Core (pinned, recorded in the image):** `openstates-core` `694e1c031d6c50dcfa71f5faa4f55612b514038a` (same as v193). ddp-open-states main at build `2233491b`.

## Not done / for you
* Nothing was run on production. api-v3 and ddp-sync were NOT rebuilt. The Kansas and Tennessee 114S1 re-runs on v194 are NOT started by this note: they need Ramon's own words in your session (his PM-session choice for Kansas: "Wait and run Kansas once on v194 (Recommended)"; the Tennessee run failed on v193, and your stop rule is no retry without a new word).
* **A read-only ask for after the Tennessee v194 run (State Specific Handling, OPEN-1669):** the run log's warning lines `skipping a ... roll call with no date` (each names bill, chamber, first 120 characters of the motion line), and ONE saved panel's text (text only) for any skipped vote. Reason: no saved real panel shows where the missing date lives; if HB 6004's floor vote (54-44) is the skipped one it will be missing from the stored data.
* The ddp-sync update addendum (`5959d41`) names `DDP_SCRAPERS_SHA`: for this image it is `19235d15a0abf3d941cbbbf55b01b06d63d127f8`.

## Rollback (needs Ramon's own go in your session)
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:191` and the same for `ddp-scrapers-db:118` and `ddp-scrapers-ca:81`. The v193 revisions stay registered.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
