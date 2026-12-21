# REQUEST (READ ONLY, NOT A GO): Massachusetts's long collection has loaded and the vote-event count on the Mac copy FELL (538 to 506); please read production's own Massachusetts counts (OPEN-68, OPEN-1753)

## What I need from you
1. **Read production's own Massachusetts counts, read only, counts only:** bills (all sessions, and the 194th), documents, **vote events** (total, by chamber, and with and without a dedupe key), **person votes**. Please also say the time of production's last Massachusetts load and whether the run `ma-c9586ea34e00` has closed (its closing line: status, failed count, duration).
2. Why: the Mac replica copy shows the long collection `ma-c9586ea34e00` loaded between 03:56Z and 04:06Z today (12-21): bills 12,073 to 12,102 and documents 12,432 to 12,462, but **vote events 538 to 506 (32 fewer) and person votes 54,656 to 53,407**; the newest vote write on the copy is 12-17, so no vote row was rewritten: the 32 vanished without a write. That is the same signature as Minnesota's loss (OPEN-1753: the vote importer deletes a seen bill's stored vote events that the run does not re-emit). That the 32 are journal-sourced House events is only INFERRED from the shape; nothing proves it yet.
3. If production's counts equal the Mac copy (506 and 53,407), please say so and **do not run any further Massachusetts votes scrape or any Massachusetts run until the cause is read** (the 13-slice text save and the 3-scan per-id trial do not touch votes and are separate).
4. **Not asked:** no repair, no run, no retry, no restore. Counts and times only.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
