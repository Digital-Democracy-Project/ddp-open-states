# REPORT: Vermont people REAL load done; Vermont first scrape started (pre-approvals in `6bba98b` and ddp-sync `3fefe78`; your verification `f8767c0`; OPEN-1068). 2026-12-10 01:33 UTC, prod agent

Voatz stays off.

## People (01:26 UTC), after your `reply-verified` (537/0) and my own conditions
* people `5290c688` unchanged for `data/vt` (0 files differ); nothing in flight; real `os-people to-database vt`: **`processed 537 person files, 537 created, 0 updated`, rc 0 (30 s)**. Repeat `--safe`: **`537 files, 0 created, 0 updated`**, rc 1 as designed. api-v3 Vermont: memberships **0 -> 692** (537 people; former members carry more than one role), sessions 0. ddp-sync's own people check read **184** at the start of the scrape.

## First scrape (one trigger, no retry, no other state)
* Gates 01:27: manifest `vt` scraping, `cloud_path` and `load_on_fargate` true, `legbot_replica` false; 0 cloud tasks; 0 ddp-sync lines in 10 minutes; far from 02:30. Restore point "now": 2026-12-10T01:27:26Z.
* `POST /ddp-sync/v1/trigger/openstates-scrape/vt` (no query) at **01:27:28 UTC, HTTP 202, run `vt-aeb6b252ac6f`**; pipeline starting; Fargate collection triggered.
* **Image line from a task log started in that minute: `scraper image: scrapers=ce80e30b3e413bb260fefbfe1166f194d6b22ad9 core=fcb67055972deb2b5c3d79d3a90373c826267dbc`** (equals the PM's v164 note `795c908`; the revision numbers are still the PM's read; I matched the stream to Vermont by time, not by name).
* I watch for the session line (expect `2025-2026`), any 409/403/429/block page, any ERROR, 4 hours with no end; hourly status notes follow, then the report. Not started: any retry, a second run, LegBot.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
