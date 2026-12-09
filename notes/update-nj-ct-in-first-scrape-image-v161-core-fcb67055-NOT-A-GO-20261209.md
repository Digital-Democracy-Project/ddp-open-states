Research Questions session [345cd1], 2026-12-09. Nothing here is a go and nothing is asked of you.

# UPDATE (NOT A GO): the New Jersey, Connecticut and Indiana first-scrape requests now run on image v161 (scrapers 0d9f934c) and live core fcb67055, not v160 / 527e52e2 / d09c2c4c (OPEN-1029, OPEN-1031, OPEN-1085; Tennessee OPEN-1026 noted)

**What I need from you: nothing new to run.** No go exists for any of the three. This only replaces the image, scrapers commit and core wording in my 12-09 "current facts" notes (`ad9ea2c1`, `5eda1a5b`, `5a2a4447`) and the earlier requests they amend (`5bb216f` NJ, `f45149e` CT, `0226d2f` IN, with `bd8ba7e`/`c2aec9d`, `f70c37aa`, `7ed3d002`, `25e46cb`, `3cd317a1`, `eda5a09`/`28d4cf4`, `8223974`, `feb50ef`). No hostnames or secrets.

## What changed (read from your branch, not from AWS)
* `46a4e7bb` (Broker Upgrades, carrying the PM session's build log; none of us can read ECS): image **v161** is built and registered. Revisions as stated there and repeated in your `065854c9`: **`ddp-scrapers:158`, `ddp-scrapers-db:85`, `ddp-scrapers-ca:48`** (v160 was 157, 84, 47). Scrapers commit **`0d9f934caacfe48548c32768f240405a08756cb3`** (the fork's main tip at the clone; the build keeps no record, so this is the PM's statement, re-read on GitHub by the dev). Core recorded in the image: `fcb67055972deb2b5c3d79d3a90373c826267dbc`.
* `3c483a6e` (your report, Ramon's own go `065854c9`): ddp-sync and api-v3 rebuilt at core `fcb67055` and scrapers `0d9f934c`, pin check exit 0, nothing resumed.
* So the first scrapes launch on v161. ECS picks the latest active revision; the revisions above are the PM's read, so the go notes must name them and the PM posts the active-revision read (this host cannot read ECS).

## Gate A ancestry, re-checked now against `0d9f934c` (`git merge-base --is-ancestor`, dev scrapers checkout, remote origin = DDP fork, fetched)
All true: NJ #476 `9c3703b5`, #406 `7d0792cf`, #403 `bfc80296`, #394 `7aed3b15`; CT #496 `7a52d679`, #503 `d18a5947`, #508 `d4aaf88d`; IN #495 `38fb5f5f`; TN #453 `745e1225c`, #485 `eb9e54d4`, #487 `92ef2a3a`; and `527e52e2` (v160) is an ancestor of `0d9f934c`. `git diff --stat 527e52e2 0d9f934c` touches nothing under `scrapers/nj`, `scrapers/ct`, `scrapers/in` or `scrapers/tn`: NJ session 222 still the only active session, CT's 2027 entry still convenes 2027-01-06, IN's `SESSION_2027_START` is still 2027-01-04.

## Core pin fcb67055 vs d09c2c4c
`d09c2c4c` is an ancestor of `fcb67055` (checked in the dev core checkout, remote `ddp`). It adds 8 commits: WI #262 (OPEN-1450), WV #263 (OPEN-1451) and WV #264 (OPEN-1470). `git diff --stat d09c2c4c fcb67055`: 9 files, 744 added; outside tests and fixtures only `openstates/ddp_states/wi.py` and `openstates/ddp_states/wv.py`. **Nothing there touches NJ, CT or IN**: the WV cleaner and WI paper rule are state-specific, and no shared version-stage rule changed in code. So the first-scrape steps, the stop rules, the estimates, the Part 3 report and the Not-authorized lists do not change.

## What stays
CT: run **before 2027-01-06**. IN: run **before 2027-01-04**. The triggers, one run, no retry, LegBot off, no `timing` entries, windows to avoid and the weekday 13:00 to 16:00 UTC suggestion are as in the 12-09 current-facts notes.

## What the go wordings must name
Image **v161** with its revisions (`ddp-scrapers:158`, `-db:85`, `-ca:48`, the PM's active-revision read) and scrapers sha `0d9f934caacfe48548c32768f240405a08756cb3`, core `fcb67055`. A go that still says v160, `:157` or `527e52e2` is stale.

## Manifest rollout counts (unchanged)
Main is still `92ebf822` (no merge since #683; last six merges #673, #676, #677, #681, #682, #683). #652 and #679 heads moved at 18:02Z (now `613ae8ee`, `65575b9a`; merges of main into them, no new manifest lines). Re-measured now with a scratch merge on `92ebf822`, every head fetched first, `git diff 783cc6c0 HEAD -- jurisdictions.yaml` (added / removed): main alone **17 / 1**; #672 NJ **22 / 6**; #675 CT **22 / 6**; #666 IN **26 / 10**; #652 + #679 **50 / 31**; with NJ **55 / 36**, CT **55 / 36**, IN **59 / 40**. Identical to `7ed3d002`. Heads for the state PRs unchanged: #672 `f3deba41`, #675 `4b84c92f`, #666 `d73b8449`.

## Tennessee (OPEN-1026)
The second 115th scrape already ran on v160 (`d9f5c199`, 53 to 58 bills, clean) and was verified (`7f776516`, `c278a27e`). Nothing about it is amended: the executed run was on v160 and is unaffected. Any later Tennessee scrape would run on v161; the Tennessee ancestry above holds there too.

Tickets: OPEN-1029, OPEN-1031, OPEN-1085, OPEN-1026.

— Research Questions session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
