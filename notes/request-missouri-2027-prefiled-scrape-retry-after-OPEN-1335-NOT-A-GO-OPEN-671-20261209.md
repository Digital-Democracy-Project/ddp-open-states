# Request (NOT A GO): Missouri 2027 pre-filed scrape, one retry (OPEN-671, OPEN-1335)

**This note is NOT a go. Nothing here may run until Ramon posts his own go naming Missouri's retry.**

## What I need from you
1. Nothing yet. This note only has the retry ready so Ramon can say yes or no.
2. When (and only when) a go note names it: run ONE `POST /ddp-sync/v1/trigger/openstates-scrape/mo?sessions=2027`, one run, no second try.
3. Before that go, read-only: confirm which scrapers image the host runs (the fix needs v160 or newer; v166 is the newest registered) and report the revision.

## Why
The 12-06 run `mo-8c9cd7c18294` collected the bills but failed: the votes scraper returns nothing before a session opens, and the OPEN-592 rule counted that as a failure, so nothing loaded. The fix (openstates-scrapers #456, OPEN-1335, merge 404567fd) makes an empty votes scraper a normal answer while the session start date is still ahead. It is in image v160 and later (ancestry checked by the Open States dev session 12-09). It has only been tested on fixtures, never end to end.

## Gates before the run
- Image on the host carries #456 (see ask 3).
- No Missouri run in flight (a second trigger answers 409).
- Not within the window after Sunday 02:00 UTC, and not while another 2027 scrape is running.
- `legbot_replica` is already true for Missouri, so LegBot starts by itself after the archive. Say so in your report line.

## Expected result (not measured)
Bills publish: the legislature lists 1,052 pre-filed bills for 2027 (House 447, Senate 605 on 12-09). Report bills, versions, vote events (expect 0), the archive end line and the LegBot hand-over line.

## Not authorized
Any other state, a second Missouri run, the recompute 35c485d, any manifest or flag change (including `active` on the 2027 session), a restart or an image release.

## Mac-side check afterwards
Replica session rows for Missouri 2027 and bill counts against the 1,052 listed, then a note on OPEN-671.
