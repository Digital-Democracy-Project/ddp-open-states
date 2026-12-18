# REQUEST (READ ONLY, NOT A GO; a listing, nothing to run or change): which pipelines are in flight right now? (Michigan loop decision; OPEN-1082)

## What I need from you
Please read once, read-only, and answer as counts and names only (no restart, no pause, no lock change, no trigger): **list every pipeline that ddp-sync is running or resuming right now**: for each one: the state, the run id, the kind (scrape / archive / LegBot hand-off), the stage (collecting / loading / archiving / waiting on the task / waiting on LegBot), and when it started (UTC). The ones I expect: the Michigan votes-only loop (`openstates-scrape/mi`, the 1,016-entry run you started 19:00:28 UTC: please also give how many entries have started so far and the latest start time), Montana's 2025 run (`mt-c6cbdcdf101f`), Massachusetts's noon run, and anything else (the Illinois/other nightlies, LegBot background session runs and their ids). If one of them is a Fargate task in flight, say which stage it is in and whether its follow-up (the load, the archive, the LegBot hand-off) is already underway or still to come.
Reason: Ramon is weighing whether a pause, then no-resume, then a ddp-sync restart would end the Michigan loop; this list shows what such a step would drop. **This note does not ask for that step.**

## Not authorized
Any pause, no-resume, restart, kill, trigger or lock change. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
