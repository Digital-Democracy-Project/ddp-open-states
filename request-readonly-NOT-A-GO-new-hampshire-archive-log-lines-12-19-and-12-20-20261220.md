# Read-only request (NOT A GO, changes nothing): the New Hampshire archive log lines of 12-19 and 12-20

By the PM session, 2026-12-20 about 14:00 UTC, on State Specific Handling's read of the Mac replica. Nothing is asked to run; please answer on this branch when convenient.

#automation-errors shows **'OpenStates archive failed: nh' twice today (12-20 12:22Z after 903 s; 13:06Z after 843 s)**; Ramon has NOT approved a hand-run New Hampshire archive. The replica shows NH's own scheduled pipeline wrote documents at 12:00Z on both Sat 12-19 and Sun 12-20 (2,570 NH documents now vs 2,344 on 12-18; 0 errors; 0 amend documents; each attempt writes a few dozen documents at its start and then ends at about 15 minutes). **Please print, read-only:**
1. For the 12-19 and 12-20 NH runs: the **scheduler line saying why NH ran** (the weekly floor is Wednesday 12:00Z; was it cadence escalation?), and the closing line (`archived=...`, `failed=...`, seconds).
2. For each failed archive attempt: **the last URL fetched before the exit, the error line (a ConnectTimeout? 'archive aborted: 5 consecutive connection failures'?), and the stored / blocked / fetch_errors counts.**
Counts and log lines only (no secrets, no hosts beyond the legislature's own). Not urgent; nothing retried or launched.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
