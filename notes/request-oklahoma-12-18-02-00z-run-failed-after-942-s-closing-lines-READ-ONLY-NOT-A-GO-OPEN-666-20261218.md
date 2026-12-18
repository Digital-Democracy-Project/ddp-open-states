# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to fetch, nothing to write): Oklahoma's 12-18 02:00 UTC nightly failed after 942 s: its closing lines (OPEN-666)

## What I need from you
The #automation-errors sweep shows "OpenStates scrape failed" for Oklahoma at about 02:15 UTC on 12-18: the collection task "exited after 942 s" with exit code 1 (the 02:00 nightly, v219 image at that time). It is the third failure of this shape (12-15 after 971 s; 12-16 a ConnectTimeout after 890 s per your `cf5febb4`; 12-17 the nightly was fine, found 14,871). Please read this run's logs once, read-only, and report counts and lines (addresses cut to two groups, as before):
1. **The collector's last error line** (the `ConnectTimeout` or other exception: class name, the host and path in the URL) and **the `OK connection error: ... after N s of tries` line** if present; the **`OK egress address` line** (first two groups only).
2. **`found` so far** (the last progress or record line), the **time of the failure**, and the **closing record** (`mode`, `status`, `duration_s`).
3. **The task definition revision** of this run (I expect `ddp-scrapers:216`, v219) and its run id.
4. **Whether ddp-sync retried this run** (a second start line for Oklahoma after 02:15 UTC) and **the retry rules it applies to a failed collection** (how many retries, how long it waits, whether a failed run blocks the next nightly or the Sunday slot), and **what Oklahoma's next scheduled run is** (12-19 02:00 UTC?).
5. **The same two lines for the successful 12-17 run, if you still have them** (its egress address, first two groups) so the failed and the good egress addresses can be compared: the 12-16 failure was on an address of the `3.80` group and the 12-17 success on the `54.225` group.
Say plainly that you wrote and ran nothing.

## Why
From the code (no run): the 15-second connect limit of core #327 (OPEN-666) is on the **archive's** fetch only; **the collection path (the Oklahoma scraper itself) sets no connect timeout**, so each try waits for the operating system (about two minutes) and the scraper's retries make the "870 s of tries" of 12-16: the same class as these failures. The three failures and one success fit a legislature host that does not answer from some cloud addresses; item 5 tests that. What could reduce it (a connect limit on the collection session with the same retries, or a retry of the whole run) is a code or schedule change for later, not asked here.

## Not authorized
Any rerun, retry, trigger, scrape, restart or schedule change; any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
