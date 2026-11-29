# REQUEST (read-only asks; the readiness list below is NOT a go): which states are ready for Ramon's go on a re-import or first run, and which are not (OPEN-536, OPEN-146). 2026-11-29 (Mac side, Onboard New States)

## What I need from you (read-only, no go needed)
1. **Maine and Maryland:** the end lines of their Sunday 11-29 02:00 UTC runs (`openstates_pipeline: done ... status=`), the image each launched on (v103 or v104), and the loaded counts, so I can re-measure on the replica. If a run is still going, say so.
2. **Florida and Virginia:** when the collections now running finish (Florida's resumed 2026 collection, Virginia's `2026` and `2026S1`), the end lines and per-session loaded counts. I do not need anything before then.
3. **North Carolina:** whether anything is running or locked for `nc` right now (read `ddp-sync status`), so Ramon's go is not met by a held lock.

## Readiness (my reading from your notes; production state is only what your notes say)
Every scorecard and order fix is in scrapers `c9b345c7`, which is what v103 and v104 carry (`ea2663e`, `42f79aa`). So **no new image is needed** for any state below.

| State | What is open | Ready for Ramon's go? | Why |
|---|---|---|---|
| North Carolina | re-import to apply the 26 relabels (OPEN-920); expect 711 bill-chambers counted, 230 earlier votes stop (`02e1360`) | **READY** for a go naming North Carolina | The fix is in the image; no blocker known. Only ask 3 above is unread. |
| Florida | 11-session label re-import (OPEN-945) is already running, 10 sessions queued behind the resumed 2026 collection by the state lock (`cd89680`) | **NO new go**; it is running | Next: your end lines (ask 2), then the backfill rerun needs its own go naming Florida. Parallel collection is not possible today (OPEN-633, 11-29). |
| Virginia | second re-import running (2026S1 triggered 07:12 UTC, `f4afcc0`) | **NO new go**; it is running | Next: end lines, then the backfill rerun (30 tracked bills) on a go naming Virginia. |
| Maine | rescrape on the image with the fixes (OPEN-948); then scorecard validators, readiness check, switch-on | **NOT YET** | Your Sunday run result is unread (ask 1); the scorecard validators for Maine have not been run (State Specific Handling's lane); switch-on is a separate go. |
| Maryland | same, OPEN-954 | **NOT YET** | Same reasons. |
| Iowa | re-import (OPEN-951 journal-page order) | **NO** | Ramon holds Iowa until OPEN-951 is live and HF 593, HF 639, HF 2480 re-check clean. |
| Georgia | no re-import in the plan; open: session rows, switch-on, OPEN-964 text check | **NOT a re-import candidate** | Its open steps are readiness and Ramon's switch-on go, not a data run. |

Nothing in this note authorizes a run. Not authorized: any re-import, backfill, scrape, rollout, switch-on or recompute; any state not named; Nevada's watched run (separate, needs a new go naming Nevada after the site answers).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
