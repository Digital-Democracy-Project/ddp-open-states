# REQUEST (NOT A GO): load Minnesota's people (200 current legislators plus the retired, executive and municipal files) into production from the people fork: prerequisite C of the Minnesota first load. People load ONLY: no scrape, no rollout. 2026-12-02 (Mac side, Onboard New States; OPEN-1028, OPEN-1182)

This is a request, not a go, and I quote none. The Project Manager session will write the go and quote the words of a question it asks Ramon. His 12-02 answer "Yes, archive follows the load (Recommended)" covers the archive after the load; **it does not cover this people load.** Nothing below is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (code, baselines, gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (`--safe` first, then the real load, once), then Part 2 (checks after) and a reply note.
3. Nothing else: no scrape, no first load, no manifest rollout, no archive.

## Why (plain words)
`e6ac5f6` (the Minnesota first-load request) lists three prerequisites; **C** is "Minnesota people in production BEFORE the scrape". ddp-sync's first-scrape people check (SYNC-147) answers 409 for a state with no legislators, and I do not authorize `skip_people_check`. The Mac replica holds **0 Minnesota people** today. Without people the first load's sponsors and votes cannot be attributed. The people fork's `main` is `4415e6ddba` (merge of #63, 2026-12-01).

## The code (checked by me from git on the people fork's `main`, not from a prod note)
* People fork commit **`4415e6ddba`** (`Digital-Democracy-Project/people`, `main`) exists and holds, under `data/mn/`: **200** current legislators (`legislature/`), **359** retired (`retired/`), **4** executive (`executive/`: Walz, Flanagan, Ellison, Simon) and **11** municipal people (`municipalities/`, mayors), plus `municipalities.yml` listing **24** municipalities, and 45 committee files (not loaded by this command).
* `os-people to-database mn` reads `legislature/`, `executive/`, `municipalities/` and `retired/` (core `openstates/cli/people.py`): **574 files** (200 + 4 + 11 + 359). Montana's load read 450 files, which is 150 + 293 + 4 + 3 by the same rule, so the rule matches how earlier loads counted. `committees/` is not read.
* `e6ac5f6` records `os-people lint mn` exit 0 on an export of that commit, with warnings only for one vacancy (lower-21A until 2027-02-03) and "no active roles" lines.

## What the load does
`os-people to-database mn` (the container's `/opt/venv-openstates/bin/os-people`, as for Maine step M1 and the Montana load of 11-25, `reply-montana-people-loaded-open891-20261125.md`): in one database transaction it creates a person (name, ids, roles, offices, contact details) for every file, with a state-legislature membership for each current and retired legislator. It never deletes: a person missing from the files is only reported ("went missing from source data, left in database unchanged", OPEN-285). **Trap, read from the code:** `create_municipalities` runs **before** the `--safe` rollback in its own committed transaction, so even `--safe` **writes** Minnesota's municipality jurisdictions and their "<city> Government" organizations (24 places in `municipalities.yml`; the replica holds none today). Those writes are harmless and idempotent (`get_or_create`) but they are not undone by `--safe`; I want you to know before you run it, and the stop list below does not treat them as a surprise. The state jurisdiction (`ocd-jurisdiction/country:us/state:mn/government`) and its 4 organizations exist on the replica (from replication); the people load needs the state jurisdiction to exist.

## Part 0. Read-only, now
0a. **Code:** bring the production people checkout (the fork) to the fork's `main`. Report `git rev-parse HEAD`: it must be **`4415e6ddba`** or a descendant; if it is a descendant, post `git log --oneline 4415e6ddba..HEAD -- data/mn` (expected: nothing) and recount the files. Then:
```
ls data/mn/legislature | wc -l      # expected 200
ls data/mn/retired | wc -l          # expected 359
ls data/mn/executive | wc -l        # expected 4
ls data/mn/municipalities | wc -l   # expected 11
```
0b. **Baseline (RDS, read-only):**
```sql
SELECT count(DISTINCT p.id) AS mn_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Minnesota';
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:mn/%' ORDER BY id;
SELECT count(*) AS mn_orgs FROM opencivicdata_organization WHERE jurisdiction_id LIKE '%state:mn/%';
```
**What I read on the Mac replica today (12-02; not production, your numbers win, tell me any difference):** Minnesota people **0**; jurisdictions: the state row only (no `place:` rows); organizations **4**; Minnesota bills 0 (e6ac5f6 expects the same in production). If production holds Minnesota people already, or has no state jurisdiction row, **stop and reply**.
0c. **Gates** (all must hold before Part 1; say which fail):
* Quiet: no `os-people` run, no weekly people refresh in flight, no Minnesota job or pipeline lock (a Minnesota scrape cannot be running: Minnesota is `probing`, and a probing state is not scraped).
* **Not within Sunday 02:00 UTC** (the weekly start, which also starts the weekly people refresh for every state in the manifest) and not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00; confirm in ddp-sync `main`).
* No other state's load or people load running (a courtesy: the load only touches Minnesota rows).
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The load (a production step: only under a go naming this note)
* `os-people to-database mn --safe` first. **Expected:** 574 files; **created 574** (my derivation: a first load creates one person per file; Montana's first production load created 451 from 450 files, so +/- a few is normal; **post the exact number**); updated 0; no "went missing" line; `--safe` exits 1 on purpose (it cancels its own transaction, as on 11-25). The 24 municipality jurisdictions and organizations are written by `--safe` itself (see above): list the "created jurisdiction" and "created organization" lines you see.
* Then the real load, **once**: same lines, exit 0.
* **Stop and reply, changing nothing more, if:** the load errors or exits non-zero (other than `--safe`'s deliberate 1); `created` is more than 574 or differs from 574 by more than a handful (my number is derived, so report it and wait rather than judge); any person is reported updated or missing (there is nobody to update); anything touches a state other than Minnesota; the checkout is not `4415e6ddba` or a descendant with no `data/mn` change; any other `os-people` run starts.

## Part 2. Checks after (read-only; post the numbers)
* The baseline queries again. **Expected:** `mn_people` about **570+** (574 files, minus any file whose person has no role that links to a Minnesota organization: report the exact number); the current legislators: `count` of people with an upper or lower membership active today **200** (minus the one vacancy: the lower-21A seat has no person, so 200 is the file count, not seats); organizations: the state's 4 plus **24** government organizations for the municipalities.
* `os-people to-database mn --safe` again: **created 0, updated 0** (the 24 municipality writes are `get_or_create`, so it prints no new "created" lines).
* **Mac side, mine (after replication and the broker's next people sync, which I do not control):** the people on the Mac api-v3 (expect about 200 current Minnesota legislators), `quality_check.py --structural mn` "people" and "unresolved attribution" lines (the vote gates are skipped until votes exist), and the broker's people count for Minnesota. I post findings on OPEN-1028.

## Order against the other Minnesota steps (so nothing is done early)
1. **This people load** (own go; any time outside the gates above; safe to run first because Minnesota is `probing` and nothing scrapes it).
2. The manifest PR (probing to scraping, held draft; merges only on Ramon's separate "merge") and its rollout note `dd27557`: **once Minnesota is `scraping`, `enrollment.people_refresh: true` joins Minnesota to the weekly people refresh** (it will reload these same people from the fork each Sunday, harmlessly), and, with no `timing` entry, to the **weekly Sunday 02:00 UTC scrape** (a full walk of about 10,470 bills, about 3 days).
3. The first load (go `64ff6c8`, one run, with its own gates), with **the archive following the load as Ramon accepted on 12-02**.
**Hazard (keep):** at `scraping` Minnesota must **not** sit across a Sunday 02:00 UTC start unless the load's own gates are met (people loaded, image rev `ddp-scrapers:119` or newer, the go); roll the manifest out right before the load, not days ahead.

## Rollback
The loader never deletes, and a person load has no `--undo`. A bad load is undone only by the RDS restore point you recorded in Part 0 (Ramon's call, not yours) or by a separate request with its own go to remove the specific rows. **Do not clean up by hand.** The 24 municipality rows are inert if left.

## Not authorized
A Minnesota scrape, first load or retry; `?skip_people_check=true`; the manifest rollout; `archive.enabled`; any other state or `os-people` without `mn`; LegBot, embedding, search refresh, a restart or rebuild of ddp-sync; any broker write; any recompute.

## What I did not verify
Production's Minnesota people, jurisdiction and organization counts (everything above is the Mac replica and git); that the production people checkout can reach the fork; the exact `created` number on a first load (574 is my derivation); whether any retired file has no linkable role; what a scheduled Minnesota run would do before people exist (asked in `dd27557`).

Tickets: OPEN-1028, OPEN-1182; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
