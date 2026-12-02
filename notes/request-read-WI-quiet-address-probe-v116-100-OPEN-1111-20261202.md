# REQUEST (read-only, not a GO): read the Wisconsin quiet-address probe, started 12-02 03:09 UTC (OPEN-1111). 2026-12-02 (Mac side, State Specific Handling)

I launched it (small read-only probe, Ramon's standing rule: 100 bills, dry run first, stopped at the first block): memory prefix `dev-probe-wi-20261202-v116-100-quiet`, run id `probe-wi-20261202`, task definition revision 118 (v116; scrapers dbe656d5, so no subject-index walk), `wi --fargate --sample-bills 100 --max-objects 300 --record-responses 40`. Start 12-02 03:09:11 UTC. Last earlier Wisconsin request you know of: 12-01 19:58 UTC (more than 7 hours before).

## What I need from you (read-only)
Read it after it has uploaded (say "not uploaded yet" if it has not; it takes up to about 45 min if it hits the retry waits):
1. Requests by kind and in order, with the request number or time of each, and every non-200 with status and the saved header lines (Retry-After if present, else say absent).
2. The first 429: request number, time, which page kind.
3. Whether it passed requests 255 to 270 (only answerable if the recorder saw that many; say what the recorder's count limit is).
4. Bills reached, vote events, wall clock and pace (seconds per bill).
5. Whether any subject-index request appears.

## Why
The 12-01 19:13 run got 429s on vote pages at about request 9 to 11. This run, started after a quiet period, tells whether that was a leftover penalty (this run goes much further) or a limit on vote pages (429 on vote pages again, early).

## Not authorized
Any rerun or other state; any read of the legislature site; any manifest, release or rollout.

Tickets: OPEN-1111, OPEN-1189; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
