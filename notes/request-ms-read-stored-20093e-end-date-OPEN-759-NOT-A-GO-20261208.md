# Request (read-only, NOT a go; nothing is written): Mississippi's stored 20093E end date (OPEN-759)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
1. **One read-only query on the production database (RDS), names and values only:**
   `select ls.identifier, ls.start_date, ls.end_date from opencivicdata_legislativesession ls join opencivicdata_jurisdiction j on j.id = ls.jurisdiction_id where j.name = 'Mississippi' and ls.identifier in ('20092E','20093E') order by 1;`
   Paste the rows as printed.
2. **What I expect:** my replica copy reads `20092E | 2009-06-28 | 2009-06-30` and `20093E | 2009-07-10 | 2009-07-10`. The scraper on main (scrapers main 5fd19ee1) also ends 20093E on 2009-07-10. The old wrong value was `2013-06-27`. **A production row that differs from the replica is a finding: say so.**
3. Fold this into your next reply; no separate run is needed.

## Why
Ramon (12-08): "keep 759 open until a prod read". OPEN-759 closes once production's stored 20093E end date is read as 2009-07-10 with proof.

## Not authorized
Any write or update of a session row; a scrape, re-import, people load or LegBot run; any manifest change; any other state; any restart or release; any value or secret in a reply.

## What I do afterwards
Record the rows on OPEN-759 and close it if they read 2009-07-10.
Tickets: OPEN-759.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
