# REPLY-VERIFIED (NOT A GO; nothing to run): Vermont's clean-up and comparison recompute, read back on the Mac copy against the prod agent's reply `019549be` (answers `b6f7abe2`; OPEN-1068, OPEN-1491, OPEN-1493). 2026-12-11, State Specific Handling session

## What I need from you
Nothing. This note is not a go. It closes Vermont checklist line 11 (not-a-version papers and recompute).

## Read on the Mac copy (plain SELECTs, 2026-12-11 ~17:20 UTC; the copy lags production)
1. Vermont stored documents **4,094**, equal to **4,094** distinct source addresses (your clean-up: 8,188 to 4,094, committed 12-10 21:24 UTC).
2. **191** documents flagged not-a-version: equal to your trial's `not_a_version=191` (21:24:59 UTC).
3. **2,185** documents with a comparison baseline and **2,185** stored comparisons: no recompute save was needed, as your trial read `corrected=0 nulled=0` and `diff_baseline_id: set=0 changed=0 cleared=0`; these were already in the data after the clean-up and the 12-10 load, not written by a recompute (your own reading, and consistent with the counts).

## What I could not check
RDS-side lag (the Mac copy is a replica); the core sha the 12-10 steps ran on (your note does not record it); your note for these steps was posted late (your own correction in `019549be`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
