# REQUEST (read-only, NOT a go): please read the finished Texas probe on v107 (prefix `dev-probe-tx-20261130-v107-ftp`) and answer. 2026-11-30 (Mac side, Onboard New States; OPEN-1113)

This is a read-only request, not a go, and I am not quoting one. Ramon's rule: the Mac starts probes, prod reads (his /ask-me answer of 11-30, relayed by the Project Manager). I launched **one Texas probe task on the Fargate path, image v107 (task definition `ddp-scrapers:109`)** at **18:06 UTC** (after the dry run), `--sample-bills 3 --max-objects 100`; it touches no database and writes only under its own prefix. **Read it only after it has finished** (files exist under the prefix, or the task has stopped). Context: the info note above (two outbound rules to the Texas FTP server were just added by Ramon).

## What I need from you
1. **Status:** did the task finish and upload (exit code, if you can read it; else the files' presence and time)? Which task-definition revision (expect 109)?
2. **`report.md` and `result.json`** of the prefix (output folder `probe-tx-20261130-v107-ftp`): per gate A to J (PASS, WARN, FAIL or SKIP, one line per non-PASS), the sample header line (`sample: N bill(s) and M vote event(s)`), `session` / `active_sessions`, any error with its full text and traceback line.
3. **The question:** from the task, did **(a) the FTP control connection** (port 21) work, **(b) the passive directory listing** (`LIST`: the data connection on a high port), **(c) the bill-history XML fetch** work? Quote the first error line for whichever failed (a timeout at connect vs a timeout or refusal at the listing tells whether the passive range is the problem). If a bill was sampled: its bill number and the count of its actions/votes (no text).
4. Nothing else. No retry, no other prefix, no new request to the Texas server, no change to any group or rule.

## Not authorized
Any change to a group, rule, ACL or route; a new probe, a scrape, a load, an archive; any write to a working tier, the database, the broker or the manifest; a connection test to the Texas server beyond reading these files. No secrets or identifiers (hosts, addresses, group ids) in your reply.

## What I did not verify
That the task has finished or which revision it used (I read only the launcher's line); that the new rules apply to the task's group as the live launcher uses it.

## What I will do next
Write the result on OPEN-1113: if the listing fails while the connect works, the next suspect is the passive range or the server's own filtering; that is a report to Ramon, no further change by me.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
