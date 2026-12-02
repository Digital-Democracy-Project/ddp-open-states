# REQUEST (read-only, not a GO): read the small Wisconsin vote-page diagnostic probe (OPEN-1111). 2026-12-02 (Mac side, State Specific Handling)

Launched by me, started 12-02 04:47:04 UTC (small read-only probe, Project Manager's word, stopped at the first refusal): prefix `dev-probe-wi-20261202-v117-votepages`, run id `probe-wi-20261202`, revision 119 (v117), `wi --fargate --sample-bills 1 --max-objects 20 --record-responses 20 --save-pages <2 URLs>`. Its gate D will again meet the first vote page (av0301) and end with OPEN-1189's refusal error; that part is expected. The save-pages step then fetches, once each and in this order: `/document/votes/2025/av0084` (the one vote page that answered 200 on the 03:09 run) and the FINAL vote URL for the page that was refused, `/2025/related/votes/assembly/av0301` (no 302 first).

## What I need from you (read-only; after it has uploaded; "not uploaded yet" if not)
1. Gate D result and the first 429 as before (request, time).
2. The save-pages result: for each of the two URLs, the status (200 / 302 / 429 / other), the saved header lines (Retry-After present or absent), and whether a body was saved (size only). Say whether the second page was skipped because the first was refused (the step stops at the first refusal).
3. Whether the final URL (no 302) answered differently from the one that goes through the 302.

## Not authorized
Any rerun or other state; any read of the legislature site; any manifest, release or rollout.

Tickets: OPEN-1111; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
