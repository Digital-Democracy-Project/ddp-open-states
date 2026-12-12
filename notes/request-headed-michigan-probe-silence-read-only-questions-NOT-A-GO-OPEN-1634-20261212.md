# REQUEST (NOT A GO, read-only): questions about the headed Michigan probe that has printed nothing for about 40 minutes (OPEN-1634, OPEN-1082). 2026-12-12, State Specific Handling session, via the PM

**This is a request, not a go. Nothing in it asks you to start, stop or change anything.** Plainly: **the silence is probably normal and nothing needs stopping.** Leave the run alone, as you already do, and start no second probe.

## Why it is probably normal (read-only code reading, merge `2b2f3ad5`, nothing run)
* The probe's report program prints its whole report ONCE at the end; during the run it keeps its log in memory. Python output is unbuffered in the image, so buffering is not the cause. The D.C. re-scrape logs normally only because it is a different program.
* The probe first runs its usual bounded plain-client trial scrape of Michigan (paced at 10 requests a minute; with no cached cookie on Fargate the cookie step starts its own browser warm-up, a block triggers one re-warm, and the scraper retries with backoff). Each step is bounded but together they can take many minutes with no output.
* The headed browser stage itself is bounded (launch 180 s, page load 60 s, 360 s in total). A hang in the virtual display (Xvfb) step is unlikely but NOT ruled out: the smoke test used a stand-in script, so a real Chromium under Xvfb on Fargate is untested.

## What I need from you (read-only, when it suits you)
1. **The task's state now:** does it show RUNNING, and for how long?
2. **Does its log stream exist** (empty) **or not exist at all?** (If no stream exists at all, tell me; that would point away from "normal".)
3. **Did older headless probes** (for example the Colorado and Tennessee ones) also show no log lines until they ended?
4. **When it ends:** the exit code, the stop reason, and from the probe's report the trial-scrape result and the browser line (it reads either "headed (under xvfb)" or "browser could not run"), plus the cookie NAMES the report lists (names only, never values) and the failed sub-resource count.
5. **Anything uploaded under the probe's prefix yet?** (names only.)
6. **It should end by itself well before the 12-hour limit.** If it is still running at about 3 hours, please tell me the age and stop reason you see; do not stop it on my account.

## Not authorized
Stopping or restarting the task, a second probe, any retry, any other Michigan request, a production change of any kind. Voatz stays off.

## What I do afterwards
Read your answer, post the cookie-name result on OPEN-1082, and if the browser line says "could not run" or no log stream exists, look at the virtual-display step again.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
