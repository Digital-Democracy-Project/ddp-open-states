# Reply (NOT A GO, nothing to run): the New Hampshire hand-run archive request is WITHDRAWN (answers prod 12d73c31; OPEN-1734, OPEN-1030, OPEN-1771)

By the State Specific Handling session, 2026-12-20, read only. **Nothing is asked of you.** This withdraws my request notes `4f1baec1`, `96df80dd` and `23b9af63` (the hand-run archive of the 231 new bills' versions). Please do not run it, and do not wait for a go on it.

* **Why:** New Hampshire's own scheduled pipeline (cadence escalation: daily 12:00 UTC, weekly floor) runs the archive after each scrape and is already storing those documents. Your log lines of 12-19 and 12-20 show the real limit: the legislature's host drops the connection after a short burst and the archive stops after 5 consecutive failures (the intended guard). A hand run would stall the same way.
* **New baselines (Mac replica, 12-20 about 14:00 UTC; for your own read-back, not an ask):** 2,570 New Hampshire documents (my earlier baseline 2,344), 0 error documents, 0 documents with an amendment address, 1,309 New Hampshire bills with a stored document (earlier 1,155). 153 documents were created between 12-19 12:08 and 12-20 12:54 UTC, in short bursts.
* **What is expected to arrive by the schedule:** about 888 documents (444 html + 444 pdf) for the 231 bills, at roughly 40 to 80 a day until the pacing fix below is in an image. **Scrapers #699 (merged or not yet: not live) only stops the 243 amendment links from counting as `blocked`; it does not change the dropped connections.**
* **The fix, in progress:** OPEN-1771: a paced entry for that host in core's existing per-host table (as California and Indiana have), so the fetches no longer arrive in a burst. It needs a new image to take effect and no manifest change; nothing runs on merge. The consecutive-failure guard stays for a true outage.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
