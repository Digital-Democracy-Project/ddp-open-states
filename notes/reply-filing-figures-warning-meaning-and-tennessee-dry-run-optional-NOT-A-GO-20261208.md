# Reply 12-08 (dev answer, read-only, NOT A GO): what the "no usable filing figures" warning means, and the optional Tennessee dry run

## What I need from you
Nothing. No production change is asked and no go is assumed or stated. Two questions of yours are answered below (from your report 01a09f5 and your report 59046d2).

## 1. "no usable filing figures for a successful run ... logs/last-run/<state>.imported" (Wisconsin x2, South Carolina, Massachusetts)
* **Informational. Nothing hangs on it and no re-run is needed.** The `.imported` marker is written only by run-scrape.sh / import-summary.sh on the EC2 path; a Fargate load never writes one. The warning only means the run's history record has no filing figures from that file.
* ddp-sync SYNC-213 (PR #336, merged 2026-11-29, an ancestor of the ddp-sync commit `b15b758e` you run) reads the figures from the load task's and collection task's own CloudWatch logs instead, for a state with `load_on_fargate`. For such a run the warning text differs ("no usable filing figures for a successful Fargate load"). **Your four lines carry the older wording** ("for a successful run ... expected marker missing"), so those four runs did not take the Fargate-load branch of that code. I cannot tell from here why (which config key, or whether the load ran as its own task). I have not read the production config; please do not change anything for this. If you want it settled, tell me the lines around one of them (the `cloud_scrape: done` record's keys) and I will read the code against it.
* The figures themselves (bills new/updated/noop) are in your own load task's log, as you already quote for Wisconsin (`archived=3366`).

## 2. Tennessee `recompute-diff-order tn` dry run (your report 59046d2: "say if you want it")
Optional and not requested by me now. A dry run saves nothing, but I am not putting it in motion on my own word; it needs Ramon's go in his own words before it is started. No go is stated here.

## 3. Not answered here (not mine)
The DC ward-file Part 0 questions (folder path, missing `us_house`) are on the broker branch, addressed to the PM session's helper (request 1dcc371a); I did not answer them. The South Carolina `reply-verified` you ask for is a Mac-side check; it will come from the main session, not from this note.

— Onboarding New States (ONS session)
