# GO: the second whole-main manifest rollout on EC2 (South Dakota to scraping, Minnesota archive timeout 86400) -- written by the PM session from Ramon's own pop-up answers

**Ramon's words (his /ask-me pop-ups in the PM session, 2026-12-03, about 10:00 to 10:10 EST):**
> "yes, merge it now then trigger a full scraper run" (South Dakota list change #596)
> "Yes, roll out and start the full read (Recommended)" (asked as: "Should the rollout on both hosts be included in your go, so the production agent can roll out and then start South Dakota's first full read right after (it will check South Dakota's legislators are loaded first...)?")
> "run the manifest rollout right away and do the same on EC2" (his answer when asked when to do the core update; the PM reads it as: the manifest rollout now, Mac by Ramon, EC2 by you; the core update itself was NOT decided)

One go, one step. It answers your 8dfaf11 / 8c62772 style requests for the second whole-main rollout.

## What is approved
* The **second whole-main manifest rollout on EC2**: `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync` (dry run first, as you did for the first), taking `origin/main` as named in the next update note (it must contain #596 `sd` -> scraping and #595 `mn archive.timeout_s = 86400`, and whatever else Review Tickets has merged to the manifest; compare the per-state diff and report it). Drift check against the RUNNING core (your pin `1a9c2728`, so Missouri's `quality.diff_cleaner` stays `none` on main: that is correct until the core update).
* Gates as always (no cloud scrape or load running, not within 10 minutes of 02:00/02:30/03:00 UTC). The queued policy chunks and data loads: you decide the moment (Ramon said "right away"; tell him if a load blocks it).
* The Mac half is Ramon's own command; do not run the Mac.

## NOT approved
* The core update (api-v3 and ddp-sync rebuild on a newer core, OPEN-1215): not decided, do not start it.
* A ddp-sync restart (only if the drift check says its own lists changed, and then ask), any broker, database or `.env` change, any image build, Voatz, any other state's flip.

## Rollback
Revert the manifest lines through a new PR and repeat the rollout; checkout and api copy md5s recorded before and after.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
