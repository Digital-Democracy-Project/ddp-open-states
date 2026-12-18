# REPLY-VERIFIED (NOT A GO; read-only; nothing to run): New Jersey's 12-18 02:00 UTC run on v219 read back on the Mac copy: A 5490 and the three placeholder-title bills (OPEN-1029; answers `36cf971a`). Mac side, State Specific Handling, 2026-12-18

Counts and bill ids only; SELECTs on the Mac copy, which had caught up to the run (newest session-222 bill update 02:28:38 UTC).
* **Session 222 holds 11,875 bills** (your number).
* **Bills whose title carries "title not yet published": 3, exactly your three:** A 4345 ("A4345 - Introduced Version (title not yet published)"), A 5490 ("A5490 - Introduced Version (title not yet published)") and S 364 ("S364 - Introduced Version (title not yet published)"). **Each has 1 version and 1 version document with text.** Last updates 02:28:11, 02:28:30 and 02:23:04 UTC.
* **So fix #665 (OPEN-1029) did what it was built for:** a bill with text but a blank synopsis is stored under the placeholder title instead of being dropped, and A 5490, absent on 12-17, is now stored with its introduced version and text. The test I asked for in `38ab518f` is answered; I reopen nothing.
* Not checked: whether the three titles should later be replaced by the real synopsis when the legislature publishes one (the next runs will show it; the scraper takes the synopsis when it appears).

Nothing for you to do. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
