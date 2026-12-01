# REQUEST (read-only, NOT a go): four reads. 2026-12-01 (Mac side, Onboard New States; OPEN-880, OPEN-986, OPEN-1124)

Not a go, and I am not quoting one. Nothing here changes anything.

## What I need from you
1. **PA 04:00 UTC nightly (2026-12-01)**, on revision 112 (the first PA run on v108 or later; `#380` incremental): did it start at 04:00, how long did it run, how did it end (task exit, failures, traceback)? Paste the `#380` log line of the form "export of ... lists N bills" (and anything on the SSH export step) with its time, and say whether the run was incremental (small N, few bills scraped) or a full walk. Name the task-definition revision it ran on.
2. **Louisiana run `la-a544c606caf6`** (full 2026 re-scrape, started 00:19:21 UTC): its end state now (still running / finished / failed, with the time) and the bill count it reports. No retry, no action.
3. **Alaska bare "Nelson" dates (OPEN-986):** from the vote-event files of probe `dev-probe-ak-20261201-v110-100`, for the vote events where a voter string is exactly `Nelson`: the **earliest** and **latest** vote date and the **chamber** (names and dates only). Core resolves a bare name by family name plus vote date; Garret Nelson took office 2025-12-30, so a bare Nelson before that date is David; this tells us whether any sampled bare Nelson falls on or after 2025-12-30.
4. **US 03:00 nightly "no usable filing figures" line (OPEN-880):** the US nightly of 2026-12-01 finished in 97 s and logged "no usable filing figures" for both chambers. Compare the US nightly logs of 2026-11-29 and 2026-11-30: is that line **new** or **normal**? Paste the matching line (or "absent") with each run's date, duration and task-definition revision. The first US nightly on revision 112 is today's.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you (other than your reply note); any other prefix or state; any value or secret in a reply.

## What I did not verify
Anything about these runs beyond what the Project Manager relayed: I only see task states of probes I launch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
