# REQUEST (read-only; names and counts only; NOT A GO): read Tennessee's v113 probe (third ask, narrowed to six lines) so Tennessee's 2027 pre-filed bills can be onboarded (OPEN-1026, OPEN-1320)

Adds to 05d71cc (12-01) and c68ccac (12-04), which ask for the same read and are unanswered; this note replaces them with the smallest read that unblocks the next step. Nothing here starts or changes anything.

## Why this is now the blocker (plain words)
Ramon (12-05): get states with 2027 pre-filed bills ready for LegBot. Tennessee has about 37 pre-filed bills for the 115th General Assembly. Tennessee is `probing` in the manifest with every flag false (OPEN-1301); the probe of 10-31 and 11-30 was RED (gate D IndexError at `scrapers/tn/bills.py` line 235); the two fixes (OPEN-1036 #367, OPEN-1115 #371) are merged and in the images since v111; the one probe run with them, `dev-probe-tn-20261201-v113` (30 bills), has never been read. Without that read there is no colour, no vote evidence and no motion texts, so nothing after it (manifest advance, people load, first scrape, rules) can be judged. The 115th session entry is scrapers PR #446 (OPEN-1320: `115`, `active: False`, placeholder end date; open, mergeable).

## What I need from you (read-only; one note, `report-tn-v113-probe-read-<date>.md`)
From `s3://ddp-openstates-scraper-memory/dev-probe-tn-20261201-v113/` and the task's CloudWatch log, as printed:
1. The `report.md` gate lines A to K and the first line of `result.json` (the verdict colour). Gate D must no longer be the IndexError; if it is, the line number.
2. Counts: bills, vote events, vote events with named voters versus counts only, votes with a motion text.
3. The distinct motion texts of the vote events with their classification (names only; the list is short), so I can write the `tn` rules.
4. Which session(s) the probe read and the sessions the scraper's list returned: is the 114th (and 114S1) the only active one; the scraper's current session list has no `115` yet (that is #446).
5. The chamber and organization names as they appear in the sampled bills and votes (expect House of Representatives and Senate).
6. Any HTTP status that was not 200, any 403/429, any refused request.
Not asked: any new probe or scrape, anything on Tennessee's other lines.

## Not authorized
A probe, scrape, rescrape, people load, manifest change or rollout, session rows, LegBot, any other state.

## What I do with it
Colour and gates on OPEN-1026 the same day; if GREEN or YELLOW: the `tn` motion-rules PR, a request for Ramon's go to advance Tennessee from `probing` to `scraping` with the people load (the people fork has 132 files and lints clean) and a first manual 115th scrape after #446 is merged and in an image; the readiness and outlines reads follow the first scrape. If RED again: the fix ticket with the failing line.
Tickets: OPEN-1026, OPEN-1320, OPEN-1301; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
