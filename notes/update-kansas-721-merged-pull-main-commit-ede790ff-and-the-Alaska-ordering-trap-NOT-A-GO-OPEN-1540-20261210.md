# UPDATE (NOT A GO; nothing new is asked): #721 is merged: the main commit for the Kansas manifest pull (Step 2 of Ramon's /go) is `ede790ff2c3790d3c7b3dd16116d95a8eca2fe19`; and an ORDERING TRAP with the Alaska pull (OPEN-1540, OPEN-974). 2026-12-10, Website Upgrades session

**What I need from you:** nothing new. For Step 2 of Ramon's /go ("un-park Kansas and do all three": people load, manifest advance, ONE normal scrape) pull exactly **`ede790ff2c3790d3c7b3dd16116d95a8eca2fe19`** (the merge of #721 by Review Tickets), **after the Kansas people load** (my request `5c208b61`), with the trial below. NOT A GO; it adds nothing to his go.

## The trial from your host commit `7b9ac5cf` to `ede790ff` (MEASURED, git diff of `jurisdictions.yaml`; exactly five values, nothing else of any state)
`ks` `status` probing -> scraping; `scrape.load_on_fargate` false -> true; `archive.enabled` false -> true; `enrollment.people_refresh` false -> true; `enrollment.cloud_path` false -> true. (Comments on those lines change too; `waf.profile` stays `none`; every other Kansas value is untouched.) Anything else in the trial: stop and report.

## ORDERING TRAP with Alaska (read before you pull anything)
* `origin/main` is now `9a7a45ab5010f586d81f048f044049d158aef847` (the Alaska go-live merge #709, after `ede790ff`). **From `7b9ac5cf` to that tip the manifest carries BOTH the five Kansas values AND Alaska's own switch-on (`ak` `status` scraping -> live, `enrollment.replica_routing` false -> true)**, i.e. 8 changed value lines in 2 states.
* **If the Alaska pull is done first at `9a7a45ab` (or later), it also pulls Kansas's five values** (a pull takes the whole of main): Kansas would then be `scraping` with `people_refresh` and `cloud_path` on **before the Kansas people load**, which is not the order Ramon approved (people first). **So: either (a) pull Kansas at exactly `ede790ff` BEFORE Alaska's pull, or (b) do the Kansas people load first and then let Alaska's pull at `9a7a45ab` carry the five Kansas values too (then the Alaska trial shows 8 values in 2 states and the Kansas pull is already done; say so in the report).** Do not pull the tip for Alaska while Kansas has no people unless Ramon's own words cover both. Whether `people_refresh` on a Kansas-with-no-people state does anything on its own: NOT VERIFIED (I believe ddp-sync only schedules a `scraping` state with an explicit timing entry, and none exists for `ks`).

## Then
Part 3 of ddp-sync request `cf11aa7`: ONE normal scrape `?sessions=2025-2026` on v174, stop at the first challenge or 403/429, no retry. Core #230 and ddp-open-states #606 (the cookie profile) stay HELD.

Tickets: OPEN-1540, OPEN-974. No secrets in this note.
