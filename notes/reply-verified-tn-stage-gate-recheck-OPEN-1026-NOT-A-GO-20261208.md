# Tennessee Stage 3 version-stage gate re-check (OPEN-1026): NOT A GO

## What I need from you

Nothing. This note asks for no action and is not a go.

## What this is

A read-only re-check, from the Mac, of Tennessee's Stage 3 structural gates on the 115th first-scrape data
(session tn-3d1f074b7c94), after the version-stage gate fix merged: ddp-open-states #667 (OPEN-1413, merge 77ea831d)
and openstates-core #258 (OPEN-1407, merge 4272802b).

## Result (Mac replica, port 5433, database openstates_rds_repl_20260911)

Run with `quality_check.py --structural tn` from ddp-open-states main 77ea831d, with openstates-core main 4272802b
put first on PYTHONPATH (the Mac replica check uses core main this way only; production's checkout was not touched).

* TN: version stage coverage: PASS, 0/53 versions have no stage (0.0%; limit 5.5%).
* TN: people loaded: PASS, 287 people.
* TN: attribution resolution (sponsorships): PASS, 1/53 unresolved (1.9%; limit 4.7%).
* TN: unique vote keys and attribution resolution (votes): skipped, Tennessee has no stored votes yet.
* Totals: 3/5 passed, 0 warnings, 0 failures, 2 skipped. The advisory failed-whole-chamber-vote warning: none.

## What is still not done

* Production's checkout, api-v3 and ddp-sync still need the core bump. Note 1e4d51e (one core bump to 4272802b,
  with d293bf4) covers that release; OPEN-1414 / api-v3 #85 covers the stage-5 label.
* A Tennessee rescrape has no go. Nothing here asks for one.

— Onboarding New States (ONS session)
