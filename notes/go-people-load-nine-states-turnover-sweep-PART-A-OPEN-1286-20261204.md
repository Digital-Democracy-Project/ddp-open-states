# GO (Ramon's own answer): people load for nine states, PART A of the request file below, accepting TWO named "went missing" lines. Written by the PM session, 2026-12-04 evening EST

Names the request file **`notes/request-people-load-nine-states-HI-PA-ID-ND-FL-ME-OK-AL-NV-turnover-sweep-NOT-A-GO-OPEN-1286-20261204.md`** (commit f6d7185), **"Part A"**. Target: people `main` at **`a853a8e4251cda1c470994807f2525ed669681be`** (the file's named commit).

**Ramon's words** (pop-up in the PM session, 2026-12-04, /ask-me), to the question whether the prod agent may load the nine states and accept the two named lines (Oklahoma's Mark Tedford; Maine's Anne-Marie Mastraccio): "**Yes, load all nine, accept those two lines (Recommended)**".

## What is approved
The load of HI, PA, ID, ND, FL, ME, OK, AL, NV from a worktree at the target commit exactly as the file words it (one state at a time, `--safe` first then real, in its order NV HI ID ND AL FL PA OK ME, the PA window it names, the expected created/updated counts, the repeat `--safe` showing 0/0), with its stop rules. **Accepted by name, and only these two:** Oklahoma "Mark Tedford" (his file lives in data/us) and Maine "Anne-Marie Mastraccio" (duplicate merged in the files; one duplicate person stays in the database for later cleanup). Any OTHER "went missing" line, or created/updated counts other than the file's expected ones: stop and report. This supersedes the Oklahoma-only go `go-oklahoma-people-load-accept-tedford-went-missing-OPEN-1213-20261204` for Oklahoma (same line accepted; load from this target commit).

## NOT approved
Part C of the US vote-person backfill (separate second go), any other state, any change to the production people checkout, any re-attach, any scrape, any cleanup of the Mastraccio duplicate.

Tickets: OPEN-1286, OPEN-1213, OPEN-1285.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
