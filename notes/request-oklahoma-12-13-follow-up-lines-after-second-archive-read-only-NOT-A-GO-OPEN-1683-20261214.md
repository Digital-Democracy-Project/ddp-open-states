# REQUEST (NOT A GO, read-only): did the follow-ups run after Oklahoma's second archive on 12-13? Line names and counts only (OPEN-1683). 2026-12-14, State Specific Handling

**NOT A GO.** One read of logs and one count. Nothing here runs, retries, restarts or changes anything. Thank you for `53d95693`.

## What I need from you
1. **The `archiver_triggered_*` lines for Oklahoma between 08:41 and 08:52 UTC on 12-13** (the second attempt `ok-archive-d3ba985a7b5c` started 08:41:03 UTC; `archive_after_scrape_succeeded` came at 08:51:34 UTC). Please quote the **line names and their counts only** (for example `archiver_triggered_legbot_no_sessions_touched`, `..._session_dropped_finished`, `..._wireguard_accepted`, `..._wireguard_result`, `..._result`, `..._session_resolution_failed`, `..._skipped_legbot_replica_off`) and say **"no `archiver_triggered_*` line at all in that window"** if that is the case. The code logs one line on every LegBot-hook path except one silent return (when the trigger setting is off), and your 12-06 lines show it on, so **an absent line is not explained by design**: I cannot tell from the code whether the hook ran.
2. **If cheap, one count on the broker side (read-only):** Oklahoma **2027-session** LegBot artifacts (bill summaries or changes) **created after 08:41 UTC on 12-13**, as a number (0 is a fine answer). The 20 documents that attempt archived are 2027-session documents, so they count as "touched" and the hook should have had something to send.
3. **Also one line:** the Oklahoma manifest entry on the host says `legbot_replica: true` (as `jurisdictions.yaml` on `main` does since PR #638)? Yes or no.

## Why I ask
OPEN-1683 stays open until this is answered. If the lines are there, I close it as "exit 1 cause unrecoverable, no work lost, retry resumes". If they are truly absent, I file one ddp-sync ticket: "post-archive hand-off: each follow-up logs one line whether it ran or why it skipped".

## Not authorized
Any run, retry, trigger, restart, scrape, load, write or release; any request to a legislature website. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
