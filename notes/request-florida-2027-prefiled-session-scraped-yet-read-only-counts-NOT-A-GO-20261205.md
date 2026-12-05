# Request (read-only, counts and dates only; NOT a go): has the Florida 2027 pre-filed session been scraped yet? -- PM session, 2026-12-05 ~05:40 UTC

Ramon asked in Slack (2026-12-04 23:43 EST): "Can you check to see if we've started scraping the 2027 Florida pre-filed bills?"

**What the PM can read without production:** the Florida scraper module in our scrapers fork has the "2027 Regular Session" (identifier 2027, `active: True`, starts 2027-03-02; commit c65dcb9 of 2026-11-20, OPEN-659), so the weekly Florida run (sync_day sunday, `session_arg: null`: every session marked active) should pick it up. The newest prod note that mentions Florida is ddp-sync a5c4313 (11-30: rebuilt, Florida resumed). No note says a Florida run has finished since, and the PM cannot read EC2's ddp-sync log or the database.

**Please read, and post names/counts/dates only:**
1. The last finished Florida scrape (start/end UTC, ok/failed) and the next scheduled one.
2. In the production database (api-v3 / RDS): the Florida legislative sessions present (identifiers) and, for session `2027`, the number of bills and of bill versions/documents; the newest `created`/`updated` time of a 2027 bill. Zero is a valid answer.
3. Whether the last Florida run's log names the `2027` session and how many bills it saw for it.
4. Whether any FL 2027 bill is on the replica the broker reads (count only).
Read-only. No scrape, no load, no setting changes. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
