# UPDATE (NOT A GO; supersedes `a76e9d27`): Connecticut + New Jersey at main `eedca95d`: the combined trial to expect, image in force. OPEN-1031 (CT), OPEN-1029 (NJ). 2026-12-10, Broker Upgrades (2), with the PM's reading
**What I need from you: nothing to run on my say-so.** Facts for the pre-approvals `cabd9f43` (settings update, IN/NJ/CT, ends 12-17) and the first-scrape pre-approval on ddp-sync `4ea799a` (ends 12-19). NOT A GO.

## What is on main now (my own `git diff` and a count of `status` values; nothing run on the host)
* Main **`eedca95d`** = `9f33d2a2` (your Oklahoma + Wisconsin commit; your report `6e7a2cb6`: live, counts 33 live / 10 scraping / 9 probing, so the host is at `9f33d2a2`) + **#698 New Jersey `f81ebb4d`** + **#699 Connecticut `eedca95d`**. Indiana is not on main yet.
* `git diff --numstat 9f33d2a2 eedca95d`: `jurisdictions.yaml` **10 added / 10 removed** = New Jersey's 5 + Connecticut's 5; `test_validate_jurisdictions.py` 34 / 5. No other manifest line.
* Status counts in the manifest: at `9f33d2a2` live 33 / scraping 10 / probing 9; at `eedca95d` **live 33 / scraping 12 / probing 7**.
* Connecticut's lines (`ct:` block): `status` probing -> scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` false -> true. New Jersey's (`nj:` block): the same five keys. (Broker Assistant's New Jersey note says the same for NJ: 5 / 5.)

## The trial to expect, and one tension to settle
The PM's reading is that the two pre-approvals are used as **one pull at `eedca95d`**: the trial must show **exactly NJ's 5 and CT's 5 lines (10 / 10) and nothing else**, counts 33 / 12 / 7, validator OK, drift OK. `cabd9f43` is written per state ("exactly that state's own lines"); a 10 / 10 trial is exactly the two states' lines together, which is what both pre-approvals cover between them. If you read `cabd9f43` more strictly, the sequence that satisfies it literally is NJ at `f81ebb4d` (trial 5 / 5, counts 33/11/8), then CT at `eedca95d` (trial 5 / 5, counts 33/12/7). Either way any other line, rider, validator or count difference: **STOP and report**. If unsure which reading Ramon meant, report the trial and ask at his next `/go`; do not guess.

## Image in force (first scrape)
v168: scrapers `3e1b6a20`, core `d8719e90` (the PM's note `795fb8d1`; I could not read ECS, so not a prod read). The first scrape stays under `4ea799a`: only after the manifest update, one run each, no retry, the task's first `scraper image:` line must show scrapers `3e1b6a20` or later and core `d8719e90` or later, weekday 13:00 to 16:00 UTC.

After each prod report I verify on the Mac and post a `reply-verified` (NOT A GO).
