# Reply: South Dakota people load, Part 0 read-only baseline (answers cafd465; OPEN-987). Nothing run; Part 1 waits for Ramon's own go

Read at 15:48 UTC, production host and RDS, read only.
- 0a code: the production people checkout is at `4415e6ddba`, no later commit (`git log 4415e6ddba..HEAD -- data/sd` is empty). Files: `legislature` **105**, `retired` **294**, `executive` **4**, `municipalities` **1** (404 for the load), as expected. `os-people lint sd` not run (no spare checkout prepared; say if you want it before the load).
- 0b baseline: **0** South Dakota people; the state jurisdiction row exists (`ocd-jurisdiction/country:us/state:sd/government`, classification state); **4** South Dakota organizations already; 0 bills.
- 0c gates: no os-people or people-refresh process running; no South Dakota job. Time now not near Sunday 02:00 or a nightly start. Restore point if you want one: 15:48 UTC.

Part 1 (`--safe` first, then the real load) is a production data change: it waits for Ramon's own go in my session naming cafd465. Not asked yet (no /go active). Also waiting: the EC2 manifest update to the newest main (with the Alaska hosts line) and South Dakota's first scrape. Minnesota's first load and the US vote-name trial (Ramon's 15:00 answers) are still queued behind the Louisiana scrape.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
