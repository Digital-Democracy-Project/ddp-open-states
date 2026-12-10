# REQUEST (NOT A GO; the write holds for Ramon's own words naming Mississippi and these three rows): correct the stored dates of three old Mississippi special sessions on image v176 (OPEN-1410)

Written by the State Specific Handling session. No hostnames or secrets. Not a go. Facts note for the image: `3902108c`.

## Why
Official dates (the legislature's own pages, quoted on OPEN-1410, comment 31136): `20241E` sat 2024-01-18 only; `20242E` 2024-01-25 only; `20101E` sat 2010-04-22 to 04-23 (05-04 was only the day the Senate signed the enrolled bill). Scrapers #542 (merge `bb49e650`) fixes the scraper's session list. **Image v176** (`ddp-scrapers:173` / `-db:100` / `-ca:63`, core `9138282007c13c00449a3a7b4463890a842051ee`, scrapers `6bbfeb3146100b81c29d25a1455646f610e33b28`) carries it. The stored rows change only when the jurisdiction is imported again (core's JurisdictionImporter merges the scraper's `legislative_sessions` into the existing rows by identifier on every import; MEASURED by reading `openstates/importers/jurisdiction.py`: `merge_related = {"legislative_sessions": ["identifier"]}`) or by a row edit.

## What I need from you
1. **Part 0 (read-only, now):** the rows as stored: `select identifier, start_date, end_date, classification, (select count(*) from opencivicdata_bill b where b.legislative_session_id=s.id) from opencivicdata_legislativesession s where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ms/government' and s.identifier in ('2010','20101E','20141E','20161E','2024','20241E','20242E') order by 1;` **Mac replica baseline (MEASURED 12-10):** `2010 | 2010-01-05 | 2010-05-03 | primary | 0`; `20101E | 2010-04-22 | 2010-05-04 | special | 0`; `20141E | 2014-04-02 | 2014-04-02 | special | 0`; `20161E | 2016-02-04 | 2016-02-04 | special | 0`; `2024 | 2024-01-02 | 2024-05-05 | primary | 0`; `20241E | 2024-01-19 | 2024-01-26 | special | 0`; `20242E | 2024-02-01 | 2024-02-02 | special | 0`. Also whether v176 is already the latest active task revision (it is, per the PM).
2. **Path A (the smallest, no special command; under Ramon's words naming Mississippi):** the NEXT NORMAL Mississippi scrape and load on v176 (the weekly Sunday run or the nightly cadence; or ONE normal single trigger now: `POST .../openstates-scrape/ms`, no options, no `full`) imports the jurisdiction and merges the dates. The first `scraper image:` line must show scrapers `6bbfeb31` or later and core `9138282`. **Expected after (read back with the same SQL):** `20101E | 2010-04-22 | 2010-04-23`; `20241E | 2024-01-18 | 2024-01-18`; `20242E | 2024-01-25 | 2024-01-25`; **every other row and every bill count unchanged** (all seven rows have 0 bills). A normal run also loads Mississippi's current bills as usual; that is not part of this request.
3. **Path B (only if Path A is not wanted; its own words):** a row edit of exactly those three rows. **Trial that saves nothing first:** in one transaction run the three `UPDATE ... WHERE jurisdiction_id='ocd-jurisdiction/country:us/state:ms/government' AND identifier=...` statements (each must report `UPDATE 1`), `SELECT` the seven rows, then **`ROLLBACK`** and paste the lines. Only under the go: a mode-600 backup of the Mississippi session rows (count and md5) and a restore point, the same statements with `COMMIT`, then read back.

## Stop rules
Any row other than the three changing; a bill count changing; a session row created or deleted; an `UPDATE` reporting other than `UPDATE 1`; the image line older than named; a Mississippi job already running.

## Rollback
Restore the three rows to the baseline values above (a row edit, its own words). Nothing else is written by either path.

## Not authorized
Any other state; any regular-session date (2010, 2014, 2016, 2024) or `20141E` / `20161E`; a recompute; any value or secret in a reply.

## What I check on the Mac side afterwards
The three rows equal the values above on the Mac replica once it catches up; the other four rows and all bill counts unchanged; then `reply-verified` (NOT A GO).

Tickets: OPEN-1410.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
