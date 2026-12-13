# GO RELAY (Ramon's own answer, in the PM session /go pop-up, 2026-12-13 23:23 UTC): Indiana relabel + recompute, TRIALS ONLY (OPEN-1085, request 35dcf8cc)
Ramon was asked: "2. PRODUCTION: Indiana relabel + recompute, TRIAL ONLY (saves nothing)" and his exact answer was: **"Yes, trials only (Recommended)"**.

**Approved:** (a) the Indiana relabel TRIAL (expected `actions changed=201` on 50 bills) and (b) the Indiana recompute TRIAL (expected to change nothing yet), both in a read-only session exactly as in request note 35dcf8cc, on ddp-sync 29d4c393 (core 42f0f069). Trials only: they save nothing.
**NOT approved:** the relabel SAVE (`--expect 201`) and the recompute SAVE: each its own go with his words naming Indiana and the numbers; any restart, scrape or other state. (He was told the save is better after the full archive.)
**Gates:** prod baselines equal the Mac copy (reported in 2015e608: actions 7,470, failure 200, amendment-failure 195, bills 935); if a trial count differs from the expected numbers, stop and report.
**Rollback:** nothing to roll back (nothing is saved).

This is a relay of Ramon's own answer, not a decision of the PM.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
