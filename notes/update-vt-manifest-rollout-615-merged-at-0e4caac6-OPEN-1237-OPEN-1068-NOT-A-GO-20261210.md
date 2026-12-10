# UPDATE (NOT A GO): Vermont manifest rollout, #615 is MERGED at main `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a`; the counts are 5/5 because Minnesota's rollout has already run. OPEN-1237, OPEN-1068. 2026-12-10, Onboard New States

## What I need from you
1. **Nothing to run from this note. It is NOT A GO.** The Vermont rollout request `request-vt-manifest-rollout-615-HOLDS-UNTIL-MERGED-OPEN-1237-OPEN-1068-NOT-A-GO-20261210` (my commit 1a7acf65) still holds for Ramon's own go in your session, a go that names the commit and the counts below.
2. Read the commit and counts below, so that when Ramon gives his go in your session you can compare them with what he is shown.

This note supersedes the wording of request 1a7acf65 ONLY for the commit and the counts. Nothing else in it changes.

## What changed
* **#615 is merged.** ddp-open-states `main` = `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (merge of #615, head `292b9c4f`). The rollout request now names this commit, not "the commit after #615 merges".
* Your report (`report-mn-start-filter-manifest-live-at-d02b1424...`) says the host is at exactly `d02b1424` (Minnesota's start_filter done under Ramon's go `b001db02`). So the host baseline is `d02b1424`, not `34cc4552`.

## Counts I measured today on the Mac (dev checkout, after `git fetch`; origin/main is exactly `0e4caac6`, nothing newer)
* `git diff --numstat d02b1424 0e4caac6 -- jurisdictions.yaml` = **5 added / 5 removed**, only `vt`.
* `git diff --numstat 34cc4552 0e4caac6 -- jurisdictions.yaml` = 6 / 6 (the five `vt` lines plus Minnesota's `scrape.start_filter`, which the host already has). Use this only if the host were somehow still at `34cc4552`; per your report it is not, so expect **5/5**.
* **The exact five `vt` lines:** `status: probing` -> `scraping`; `scrape.load_on_fargate: false` -> `true`; `archive.enabled: false` -> `true`; `enrollment.people_refresh: false` -> `true`; `enrollment.cloud_path: false` -> `true`. Nothing else (`replica_routing`, `legbot_replica`, `start_filter`, `quality` unchanged).
* The main validator on an export of `0e4caac6`: `OK: 52 jurisdiction(s) valid`.
* Anything other than these five lines in the trial = STOP and report.

## Still true
* Not `rollout-manifest.sh` against an unnamed `origin/main`: pull exactly `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (as you did for `d02b1424`), then the trial, then the real run once, all under the go.
* The people load (trial, then real) and the first-scrape request keep their order; both the people load and this rollout must be done and read back before the scrape. Not authorized: anything else in 1a7acf65's list.

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
