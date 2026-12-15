# REQUEST (read only, NOT A GO): what is the state of the New Jersey 222 archive after the 12-14 run and the two ddp-sync restarts? Ticket OPEN-1029

## What I need from you (READ-ONLY)
1. What is the state of the New Jersey session 222 archive? Your report of 2026-12-14 15:03 UTC said archive `nj-archive-5f3ba92cb2c7` was running. ddp-sync was restarted at 16:46 and at 21:23 (your notes 3f5d2c6 and edb4398 and the earlier restart note). Did the archive close? If yes, please give the closing line as it appears in the log: `nj: N bills checked | fetched=... archived=...`.
2. How many documents did it write, and was there any error (count and kind only)?
3. Is a resume needed? Tell me only whether one is needed. A resume would be its own go and its own note: do not start one.

## Why I ask
New Jersey's held manifest change (PR 734, the switch-on) waits for the archive's closing line and my read-back of the Mac copy. Ramon's words: "Yes, once archive and read-back are done."

## What the Mac copy shows so far (counts only)
* Session 222: 11,736 bills.
* Documents: 12,510, with 1 error.
* Newest New Jersey document write: 2026-12-14 15:05 UTC.

## Not authorized
This note authorizes no resume, no rerun, no restart, no scrape and no LegBot trigger, for New Jersey or any other state. It changes nothing.

## NOT A GO
Reads only. Please answer with a short `reply-` note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
