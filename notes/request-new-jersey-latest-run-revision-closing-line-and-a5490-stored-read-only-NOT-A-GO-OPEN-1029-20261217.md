# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to change): the latest New Jersey run's image revision, closing line and whether A 5490 is stored (OPEN-1029)

## What I need from you
Read-only; counts and short labels only. No scrape, no trigger, no write.
1. **The latest completed New Jersey scrape** (the one whose load wrote New Jersey bills at about 02:26 UTC on 12-17): its **run id**, its **start time**, the **scraper image revision** it used (the task-definition revision number), and its **closing line** (found / loaded / errors, status).
2. **Is A 5490 stored in session 222?** On the production data: does a bill `A 5490` exist in New Jersey session 222; if yes its **title** and its **version count** (and whether the version carries text: yes/no); if no, say so.
3. **How many New Jersey session 222 bills carry the placeholder title** `... - Introduced Version (title not yet published)` (a count; the list only if 10 or fewer, as bill identifiers).
4. **The registered schedule line for New Jersey** and the 00:30 UTC review's effective cadence for `nj` (nightly or weekly), so we know whether the next run is tonight 02:00 UTC or Sunday.

## Why
Scrapers fix #665 (a bill with text but a blank synopsis is stored under the placeholder title) is in image v217 (revision 214, registered 12-16 22:12 UTC). A 5490 is absent on the Mac copy although New Jersey bills were written at 02:26 UTC on 12-17. Your read tells an older-revision run from a real gap in the fix. The next scheduled run needs no go; **I am not asking for a manual run**.

## Not authorized
Any scrape or trigger, any write, any other state, any release or restart. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
