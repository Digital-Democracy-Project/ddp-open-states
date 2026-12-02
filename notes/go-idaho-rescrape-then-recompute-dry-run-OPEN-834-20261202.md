# GO: Idaho, one rescrape then the recompute DRY RUN (OPEN-664, OPEN-834, OPEN-682) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 06:20 UTC = 01:20 EST).** Question asked: "Idaho: all Idaho fixes are in the newest scraper image. Two production steps are waiting: rescrape Idaho, then recompute its scorecard numbers (the 'OPEN-834 recompute'). May the production agent run them?" Option I recommended: "Two production steps naming Idaho only, in that order, with a trial run first." His answer: **"Rescrape, then recompute (Recommended)"**. (Recorded on OPEN-664 comment 26420 and OPEN-834 comment 26421.)

This is the go for the request note `request-idaho-rescrape-then-recompute-trial-first-OPEN-834-20261202.md` (commit 6a0f7a9).

## Approved
Part 0 (read-only), Part 1 (the one rescrape `id?full=true&sessions=2026` on revision 121 or newer), Part 2 (read-only checks) and Part 3 (the recompute **dry run**, the trial), Idaho only, exactly as the note says, with its gates and stop conditions. Stop after Part 3 and report. Any change shown by the dry run is a finding to report, not a failure.

## NOT approved
**Part 4 / any recompute `--commit`: Ramon's word was "recompute" with a trial run first; the commit needs the note's second step (Onboard New States' `reply-verified-idaho-trial-...` note saying the trial lines call for one) AND will be put to Ramon again if the trial shows any change (expected: zero). If the trial reads `corrected=0 nulled=0` and `changed=0`, there is nothing to commit: say so.** Do not overlap this with the Montana rescrape (97b5011), the Oklahoma retry (848b8b1) or the Virginia relabel (b988d80): one heavy load at a time, avoid Sunday 02:00 UTC and nightly starts. Any other state, any restart, release or rebuild; the rollback by RDS restore is Ramon's call. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
