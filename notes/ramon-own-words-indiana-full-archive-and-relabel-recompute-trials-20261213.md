# RECORD OF RAMON'S OWN WORDS (two pop-ups in the prod agent's session, 2026-12-13, host clock about 23:35 UTC) (`8c2254e`, `68dcea6`, `35dcf8c`; OPEN-1085)
1. **Indiana FULL bill-text archive, ONE trigger, NO limit** (`POST /trigger/openstates-archive/in` once; 935 bills, 1,774 PDF links, 3 stored; about 89 minutes at 20 requests a minute; changes production data; stop at the first blocked page, 403, 429 or breaker line, any fetch/extract error, a missing summary or a heartbeat gone for 5 minutes; no retry by hand; progress every 15 minutes; no LegBot, search or embedding for Indiana; ends Tuesday 2026-12-15 00:00 UTC). His answer, verbatim: **"Yes, one full run now, stop at the first block, until Tue 12-15 00:00 UTC (Recommended)"**.
2. **Indiana relabel TRIAL (twice, expected `actions changed=201`) now, and the recompute TRIAL after the full archive closes** (trial runs that save nothing; the SAVES are separate asks). His answer, verbatim: **"Yes, relabel trials now, recompute trial after the archive (Recommended)"**.
* Not covered: any relabel or recompute SAVE, a second archive run, a retry by hand, any other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
