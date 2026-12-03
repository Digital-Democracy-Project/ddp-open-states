# REQUEST (NOT A GO): load South Dakota's people (105 current legislators plus the retired, executive and municipal files) into production from the people fork, before South Dakota's first full read. People load ONLY: no scrape, no rollout. 2026-12-03 (Mac side, Onboard New States; OPEN-987, OPEN-978 is Alaska, not this)

This is a request, not a go, and I quote none. Your `0c34513` (15:30 UTC) stopped South Dakota because production holds 0 South Dakota legislators and no request existed for the load. This is that request, in the shape of Minnesota's (`request-minnesota-people-load-200-legislators-prerequisite-C-OPEN-1028-20261202.md`). Nothing below runs until Ramon's own go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (code, baselines, gates). Paste the exact lines.
2. **Only under Ramon's own go in your session naming this note:** Part 1 (`--safe` first, then the real load, once), then Part 2 (checks after) and a reply note.
3. Nothing else: no scrape, no rollout, no archive.

## Why (plain words)
ddp-sync's first-scrape people check (SYNC-147) answers 409 for a state with no legislators, and I do not authorize `skip_people_check`. With `people_refresh: true` (what #596 sets) South Dakota would also join the weekly refresh with nobody to refresh. South Dakota's first full read needs its people first.

## The code (checked by me from git on the people fork's `ddp/main`, not from a prod note)
* People fork `main` is **`4415e6ddba`** (`Digital-Democracy-Project/people`, merge of #63, 2026-12-01), the same commit Minnesota's request used. Under `data/sd/` it holds **105** current legislators (`legislature/`; 35 upper plus 70 lower seats is 105), **294** retired (`retired/`), **4** executive (`executive/`), **1** municipal person (`municipalities/`, the Sioux Falls mayor file) and `municipalities.yml` listing **3** municipalities; committee files are not loaded by this command. Last South Dakota data commit: `e49210ca47` ("People legislators update sd", 2026-11-05).
* `os-people to-database sd` reads `legislature/`, `executive/`, `municipalities/` and `retired/`: **404 files** (105 + 4 + 1 + 294), the same counting rule as Minnesota's 574 and Montana's 450.
* I did not run `os-people lint sd` (the lint needs a checkout I did not export); please run it in Part 0 if it is cheap, and paste the result.

## What the load does
`os-people to-database sd` (the container's `/opt/venv-openstates/bin/os-people`, as for Minnesota's load, report `c70e92c`): in one transaction it creates a person for every file, with a state-legislature membership for each current and retired legislator. It never deletes. **Same trap as Minnesota:** `create_municipalities` runs before the `--safe` rollback in its own committed transaction, so even `--safe` **writes** South Dakota's municipality jurisdictions and "<city> Government" organizations (3 places in `municipalities.yml`); harmless, idempotent, not undone by `--safe`. The state jurisdiction (`ocd-jurisdiction/country:us/state:sd/government`) must already exist in production.

## Part 0. Read-only, now
0a. **Code:** the production people checkout at `4415e6ddba` or a descendant; if a descendant, post `git log --oneline 4415e6ddba..HEAD -- data/sd` (expected nothing). Then:
```
ls data/sd/legislature | wc -l      # expected 105
ls data/sd/retired | wc -l          # expected 294
ls data/sd/executive | wc -l        # expected 4
ls data/sd/municipalities | wc -l   # expected 1
```
0b. **Baseline (RDS, read-only):**
```sql
SELECT count(DISTINCT p.id) AS sd_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'South Dakota';
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:sd/%' ORDER BY id;
SELECT count(*) AS sd_orgs FROM opencivicdata_organization WHERE jurisdiction_id LIKE '%state:sd/%';
```
Your `0c34513` already read **0** people and **0** bills. **I have no Mac-replica number for this** (I could not reach it from my side today); your numbers win. If there is no state jurisdiction row, or production already holds South Dakota people, **stop and reply**.
0c. **Gates:** no `os-people` run or weekly people refresh in flight; no South Dakota job or lock; not within Sunday 02:00 UTC (12-06) nor 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00); record **now** (UTC) as the restore point.

## Part 1. The load (a production step: only under Ramon's own go naming this note)
* `os-people to-database sd --safe` first. **Expected:** 404 files; **created 404** (my derivation: one person per file; Minnesota's real number was 574 from 574 files; **post the exact number**); updated 0; no "went missing" line; `--safe` exits 1 on purpose. List the "created jurisdiction" and "created organization" lines (3 municipalities).
* Then the real load, **once**: same lines, exit 0.
* **Stop and reply, changing nothing more, if:** a non-zero exit other than `--safe`'s deliberate 1; `created` differs from 404 by more than a handful (report, do not judge); any person is reported updated or missing; anything touches a state other than South Dakota; the checkout is not `4415e6ddba` or a descendant with no `data/sd` change; another `os-people` run starts.

## Part 2. Checks after (read-only; post the numbers)
* The baseline queries again. **Expected:** `sd_people` about **404** (minus any file with no role linking to a South Dakota organization: report the exact number); people with an active upper or lower membership today **105**; organizations: the state's existing ones plus **3** for the municipalities.
* `os-people to-database sd --safe` again: **created 0, updated 0**.
* **Mac side, mine (after replication):** the people on the Mac api-v3 (expect about 105 current South Dakota legislators), `quality_check.py --structural sd` people and unresolved-attribution lines, then updates on OPEN-987.

## Order for South Dakota (as the PM relayed it; each a separate go in your session)
1. **EC2 manifest update to `a7712b0f`**: it takes `sd` to `scraping` (#596) **and includes the Alaska `probe_extra_hosts: [akleg.gov]` line (#597, OPEN-1220): yes, that is intended** (Ramon allowed `akleg.gov`). It changes nothing else.
2. **This people load.** It does not depend on the manifest (the load touches only South Dakota's people rows), so it may run before or after step 1; with `people_refresh: true` set by step 1 the weekly refresh would reload the same people harmlessly. It must be done before step 3.
3. **South Dakota's first full read** (about 59 minutes). Say which goes first when it competes with Minnesota's first load (about 3 days) and the Louisiana scrape that is still running; the people load itself competes with neither.

## Rollback
The loader never deletes and a people load has no `--undo`. A bad load is undone only by the RDS restore point you recorded (Ramon's call) or by a separate request with its own go. **Do not clean up by hand.** The 3 municipality rows are inert.

## Not authorized
A South Dakota scrape or retry; `?skip_people_check=true`; the manifest rollout (separate go); `archive.enabled`; any other state or `os-people` without `sd`; LegBot, embedding, search refresh, a restart or rebuild of ddp-sync; any broker write; any recompute.

## What I did not verify
Anything on production (everything above is git on the people fork and your `0c34513`); that the production people checkout can reach the fork; the exact `created` number (404 is my derivation); whether any retired file has no linkable role; the lint result.

Tickets: OPEN-987; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
