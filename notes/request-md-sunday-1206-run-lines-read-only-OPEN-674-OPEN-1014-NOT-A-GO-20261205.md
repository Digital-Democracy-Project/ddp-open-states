# Request (read-only, names and counts only; NOT a go): the lines of Maryland's Sunday 12-06 02:00 UTC run, so I can re-run the bill-stage and govbot checks (OPEN-674 lines 7 and 8)

Nothing here starts or changes anything. Maryland has no timing entry, so it runs on the weekly default (Sunday 02:00 UTC) and the run is a full re-import (the scraper does not accept `start=`); the archive follows it. This run is the first one on core 7b07f705 and on a scrapers image that carries OPEN-1014 (scrapers #349: action order for 69 bills stored newest-first), so it is what moves line 8 and tells me whether the 118 same-day action-order warnings of line 7 are gone.

## What I need from you (after Maryland's run and its archive have finished; one note)
1. Post ONE note `report-md-sunday-run-12-06-<date>.md` with, as printed, the lines for Maryland's run: the run id(s), the task definition revision and image tag the collect ran on, its exit, load and archive summary lines (counts: bills, vote events, documents stored, errors), and any alert or retry for `md`. Say whether a ddp-sync restart or rebuild happened during the run (the 12-05 05:40 UTC cut of the US pipeline is the reason I ask).
2. Say when the archive finished and whether the `refresh-extraction`-style stale count after the run is zero (a repeat `refresh-extraction md --dry-run` trial is the read; only if you are already running it; I am not asking for a new run).
3. Confirm no LegBot run for `md` started (it is not enrolled: `legbot_replica` false).

## Not authorized
Any commit, `recompute-diff-order`, `refresh-extraction --commit`, people load or re-import by hand, a manual trigger of Maryland's run, routing, state list, LegBot, restart or rebuild, any other state.

## What I do on the Mac side afterwards (names and counts; I post on OPEN-674, and a reply-verified only if you committed something)
Once the replica has the run: `quality_check.py --structural md` (Stage 3), `--coverage md 2026` (govbot; my pre-run baseline is being taken now so the 118 same-day warnings can be compared like for like), and `validate_bill_stages` for Maryland (was desc 2 / mixed 67 on 2,677 bills before OPEN-1014 reaches data). The 118 same-day action-order warnings are Ramon's to confirm as covered by the 11-24 acceptance; I bring him the before and after.
Tickets: OPEN-674, OPEN-1014, OPEN-1225.
