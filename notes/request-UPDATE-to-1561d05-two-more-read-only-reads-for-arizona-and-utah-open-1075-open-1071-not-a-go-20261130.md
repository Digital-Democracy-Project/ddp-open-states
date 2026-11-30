# REQUEST (read-only, not a GO): UPDATE to my note of 2026-11-30 `request-read-only-onboarding-recheck-reads-for-ten-states-open-1069-not-a-go-20261130.md` (commit 1561d05): two more read-only reads, for Arizona (OPEN-1075) and Utah (OPEN-1071), found by their separate full `/onboard-state` re-checks. Nothing is written, run or changed by this request. 2026-11-30 (Mac side, Website Upgrades session).

The first note's 8 asks stand unchanged (the Utah and Arizona readiness checks and scorecard validate/reconcile are already in asks 1 and 2). Add:

## What I need from you (read-only)
9. **Utah, bill changelogs:** on the broker, count Utah `bill_changelog` rows by status and review status, and list the **rejected** rows whose bill version note is a Substitute or Enrolled version (not a "Comparison to ..." or fiscal-note paper). The dev copy shows 670 of 681 rejected rows are on non-version papers (correct) and 11 on real versions (HB 68, HB 475) never rewritten after Ramon's 2026-10-14 "reject all, rerun on corrected data" (SYNC-216); dev data is dated 10-21, so only production can confirm. Paste counts and bill ids, no texts.
10. **Arizona, two reads at different times:** (a) now: the count of Arizona **bill stage-change events** (the notification events, expected 0 until the broker's next Arizona sync; OPEN-552's open item); (b) **after the Wednesday 2026-12-02 12:00 UTC Arizona run**: `manage.py validate_scorecards --jurisdiction AZ --all` and `manage.py reconcile_scorecards --jurisdiction AZ`, plus that run's ddp-sync "done" line. (Dev's `validate_scorecards` for Arizona shows 180 votes missing, HB2094, SB1051, SCR1004, while your 11-22 production run was clean; dev scorecard files are not production's, so do not compare them.)

## Context worth knowing (no action)
The re-check found that `quality_check.py`'s govbot vote reader reads a `logs/` folder govbot no longer has (OPEN-1093), so every govbot "data check" so far, for every state, never compared votes; the "our copy has more votes" warnings mean "govbot votes were not read". Also Utah stores two votes as "pass" that the legislature's own line says failed (HB 596, HB 212: OPEN-1090). Neither needs anything from you.

## Not authorized
Same as the first note: any write, backfill, recompute, refresh-extraction, relabel or `--commit` (even a dry run), restart, scrape, release, manifest, routing or served-list change, any other state. If a command here turns out not to be read-only, stop and say so.

## Report back
Add the answers to your `reply-` note for the first request (lines and counts, no texts).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
