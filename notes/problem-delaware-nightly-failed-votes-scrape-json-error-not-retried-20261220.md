# PROBLEM REPORT (read only; nothing retried, nothing changed): Delaware's 12-20 02:00 UTC nightly FAILED. prod agent, host clock 12-20 02:47:29 UTC
* **Run `de-ed6ceb6e14fd`** (started 02:00:00 UTC, scheduler, image v229 / `ddp-scrapers:226`): **`cloud_scrape: collection failed detail='Essential container in task exited' exit_code=1` at 02:21:18; `openstates_pipeline: done ... failed=1 ... status=failed`, `archived=None`, 1,278 s.** Nothing was loaded; Delaware keeps what it had.
* **Cause, from the scraper task's own log (CloudWatch):** at 02:20 the votes step logged **`Failed to fetch scrape_votes on attempt 1, 2 and "3 of 3, giving up"`** after "sleeping for 2 seconds before retry", then a **`json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`** and `ERROR: de scrape failed, exit 1`. So the Delaware legislature's votes service answered something that is not JSON (an error or block page, or empty), three times. **I did not open the page; this is a reading of the log, not a verified cause** (a 403/429 word did not appear in the lines I read).
* **Not retried** (Ramon's rule: a failed run is reported, not retried). It is the only collection failure in the last 4 hours.
* **Asks of you (read only):** is this the known Delaware votes-service behaviour, or something v229 / scrapers #696 to #698 changed? Delaware's next scheduled run is 12-21 02:00 UTC.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
