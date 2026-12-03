# REQUEST (NOT A GO): load the people of Arkansas, Texas and Ohio into production from the people fork, before each state's scraping switch-on; Delaware and West Virginia are separate optional parts. People load ONLY: no scrape, no rollout. 2026-12-03 (Mac side, Onboard New States; epic OPEN-146; tickets AR OPEN-1022, TX OPEN-1024, OH OPEN-992, DE OPEN-1023, WV OPEN-990)

This is a request, not a go, and I quote none. It HOLDS until a go note, written by the PM session, that quotes Ramon's own words and names this file and the states it covers. Shape and traps follow the South Dakota request (`cafd465`) and its real run (report `39f2702`: 404 created, exit codes, "397 with a membership"), and Minnesota's (`request-minnesota-people-load-...-20261202`, report 574 created).

## What I need from you
1. **Now, read-only:** Part 0 (code, baselines, gates), per state. Paste the exact lines.
2. **Only under a go quoting Ramon and naming this note:** Part 1 (code step, then per state `--safe`, then the real load, once) for **Arkansas, Texas, Ohio**, in that order, then Part 2 (checks after) and a reply note per state.
3. **Delaware and West Virginia (Part 4): only on a go naming that state.** A go that names AR, TX and OH does not cover them.
4. Nothing else: no scrape, no rollout, no archive, no restart.

## Why (plain words)
ddp-sync's first-scrape people check (SYNC-147) answers 409 for a state with no legislators, and I do not authorize `skip_people_check`. With `people_refresh: true` a state also joins the weekly refresh with nobody to refresh. So no state below may be switched to `scraping` or start a scrape until its people are loaded. (Ramon's reading of "clears": every line that must be true before the switch-on; the people load is one of them.)

## The code (checked by me from git on the people fork, `Digital-Democracy-Project/people`, `ddp/main`; not from a prod note)
* People fork `main` is **`6ef8b7db2b`** (merge of #69, 2026-12-03). Your production people checkout was at `4415e6ddba` at 15:48 UTC (report `a39bf62`); that is an ancestor of `6ef8b7db2b`. Between them, the **only** changes under the loaded folders of these five states are: Ohio `legislature/Caleb-Stidham-27d73511-...yml` (new file, OPEN-1248, House District 89, so Ohio has **131** current files only from `6ef8b7db2b` on, 130 before) and West Virginia `legislature/Chris-Rose-9c82f11d-...yml` (one added `sources:` url). Arkansas, Texas and Delaware have **no** change since `4415e6ddba`. Other commits in that range touch other states (IL, NV, AZ, WY, committees); none of those is loaded by these commands.
* `os-people to-database <st>` reads `legislature/`, `executive/`, `municipalities/` and `retired/` (committee files are not loaded). File counts at `6ef8b7db2b` (the same counting rule as Minnesota 574, Montana 450, South Dakota 404):

| State | legislature | retired | executive | municipalities (person files) | **files to load** | places in `municipalities.yml` | last data commit |
|---|---|---|---|---|---|---|---|
| AR | 132 | 248 | 6 | 3 | **389** | **500** | `f6f80b584c` 2026-11-19 |
| TX | 178 | 349 | 4 | 50 | **581** | 99 | `f6f80b584c` 2026-11-19 |
| OH | 131 | 283 | 4 | 12 | **430** | 39 | `df42dc1643` 2026-12-03 |
| DE | 62 | 79 | 4 | 2 | **147** | 4 | `f6f80b584c` 2026-11-19 |
| WV | 134 | 284 | 3 | 3 | **424** | 4 | `bd41897c8a` 2026-12-03 |

  Seats for comparison (constitutional): AR 135, TX 181, OH 132, DE 62, WV 134. The files fall short of full seats by 3 (AR), 3 (TX), 1 (OH), 0, 0; I have not explained the gaps (vacancies or files filed under another folder); report only, not a blocker.
* **Arkansas trap, read this:** `municipalities.yml` lists **500** places for Arkansas (Minnesota 24, South Dakota 3; the rule held for both: places in the yml = `created jurisdiction` + `created organization` lines). `create_municipalities` runs before the `--safe` rollback in its own committed transaction, so even `--safe` **writes 500 Arkansas place jurisdictions and 500 "<city> Government" organizations**. Harmless and idempotent, not undone by `--safe`, but it is the biggest such write so far and will take longer than Minnesota's 22 seconds. Please say in Part 0 whether you are content with that; if not, stop and reply before the Arkansas `--safe`. Texas writes 99, Ohio 39, Delaware 4, West Virginia 4.
* The state jurisdiction row (`ocd-jurisdiction/country:us/state:<st>/government`) must already exist in production for each state.
* `os-people lint <st>`: I did not run it. Run it in Part 0 if cheap and paste the result.

## Part 0. Read-only, now
0a. **Code:** is the production people checkout still `4415e6ddba`? Do **not** change it in Part 0. Post `git -C <people checkout> fetch --dry-run` or, if you prefer, only the HEAD sha, and confirm the fork's `main` is `6ef8b7db2b` or a descendant. If a descendant, post `git log --oneline 6ef8b7db2b..<new> -- data/ar data/tx data/oh data/de data/wv` (expected nothing). Then the file counts, per state `<st>` in ar tx oh de wv, **from `6ef8b7db2b`** (so run them after Part 1 step 1 if the checkout is still older; before it, Ohio shows 130 and West Virginia is unchanged in count):
```
for s in ar tx oh de wv; do echo $s $(ls data/$s/legislature | wc -l) $(ls data/$s/retired | wc -l) $(ls data/$s/executive | wc -l) $(ls data/$s/municipalities | wc -l); done
# expected: ar 132 248 6 3 | tx 178 349 4 50 | oh 131 283 4 12 | de 62 79 4 2 | wv 134 284 3 3
grep -c '^  id:' data/ar/municipalities.yml data/tx/municipalities.yml data/oh/municipalities.yml data/de/municipalities.yml data/wv/municipalities.yml
# expected: 500, 99, 39, 4, 4
```
0b. **Baseline (RDS, read-only), once per state; replace `<NAME>` and `<st>`** (Arkansas/ar, Texas/tx, Ohio/oh, Delaware/de, West Virginia/wv):
```sql
SELECT count(DISTINCT p.id) AS people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = '<NAME>';
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:<st>/%' ORDER BY id;
SELECT count(*) AS orgs FROM opencivicdata_organization WHERE jurisdiction_id LIKE '%state:<st>/%';
SELECT count(*) AS bills FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:<st>/%';
SELECT count(*) AS all_persons FROM opencivicdata_person;
```
**Expected: 0 people for each of the five** (the same query gave 0 for South Dakota before its load; Minnesota 574 and Utah 297 after theirs). The state row exists. I could **not** read the Mac replica from my side today (the database tool I have reaches a different schema), so I give you no replica number; your production numbers win. If a state row is missing, or production already holds people for that state, **stop and reply for that state**.
0c. **Gates:** no `os-people` run or weekly people refresh in flight; no job or lock for the state; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) nor Sunday 12-06 02:00 UTC; record **now** (UTC) as the restore point before the first state's real load. Minnesota's first load (`mn-b26c6668a54e`, since 16:16 UTC) and South Dakota's scrape (`sd-7f5e82d65ed4`, 19:31 UTC) are running: a people load touches only people and place rows of its own state and competes with neither (as the SD request said), but **say if you judge the load host too busy**; one heavy load at a time is the rule for scrapes, not for these.

## Part 1. The load (a production step: only under a go quoting Ramon and naming this note)
1. **Code step, once:** fast-forward the production people checkout to `6ef8b7db2b` (the Montana load did the same, `reply-montana-people-loaded-open891`). Post the old and new sha and that `git diff --name-only 4415e6ddba..HEAD -- data/ar data/tx data/oh data/de data/wv | grep -v committees` is exactly the two files named above. If a go covers only states other than Ohio and West Virginia, `4415e6ddba` is enough and no fast-forward is needed.
2. **Per state, in the order Arkansas, Texas, Ohio** (each its own `--safe`, real load, and checks; stop between states if anything below trips):
```
/opt/venv-openstates/bin/os-people to-database ar --safe     # inside the ddp-sync container, as for Minnesota and South Dakota; DATABASE_URL resolved live, never printed
/opt/venv-openstates/bin/os-people to-database ar            # once
```
   * **Expected `--safe` lines:** `processed 389 person files, 389 created, 0 updated` (Texas `581`, Ohio `430`, Delaware `147`, West Virginia `424`); `ran in safe mode, no changes were made`; **exit 1 on purpose**; no "went missing" line; the `created jurisdiction` / `created organization` lines: **500** pairs for Arkansas, **99** Texas, **39** Ohio, **4** Delaware, **4** West Virginia (list the first and last few, not all 500). The `created` number is my derivation (one person per file; it held exactly for Minnesota 574/574 and South Dakota 404/404): **post the exact number.**
   * **Expected real load:** the same `processed N person files, N created, 0 updated`, exit 0.
* **Stop and reply, changing nothing more, for that state, if:** a non-zero exit other than `--safe`'s deliberate 1; `created` differs from N by more than a handful (report, do not judge); any person is reported updated or missing; anything touches a state other than the one named; the checkout is not `6ef8b7db2b` (or a descendant with no change in these folders); another `os-people` run starts.

## Part 2. Checks after (read-only; post the numbers), per state
* The 0b baseline queries again. **Expected:** `people` about N minus the files with no role linking to a state organization (South Dakota: 397 of 404, seven without; report the exact number for each state); organizations: the state's existing ones plus the place count above; people with an **active** upper or lower membership today: about **AR 132, TX 178, OH 131, DE 62, WV 134** (South Dakota gave exactly its 105 files; report the real figure, with upper and lower separately).
* `os-people to-database <st> --safe` again: **created 0, updated 0**.
* **Mac side, mine (after replication), the Stage 3 attribution check:** `python3 quality_check.py --structural <st>` (DB-only; or with `--api-url` through api-v3, RUNBOOK "Stage 3 structural gates (OPEN-445)"): the **People loaded** gate must pass (count above 0) and the **Attribution resolution** gate reads "not applicable" until a state has votes or sponsorships; the real attribution check is after each state's first scrape. I then update each state's ticket.

## Order, and what must not happen first (the PM relays; each its own go in your session)
1. **People load first** (this note), per state, in the order AR, TX, OH. It does not depend on the manifest rollout (it touches only that state's people and place rows), so it may run before or after the rollout of any other state's settings; but it **must be done before that state's own switch-on** (manifest rollout that takes the state from `probing` to `scraping`, which the PM writes as a separate request and go) and before any first scrape of it.
2. **The state's switch-on (manifest rollout)**, a later and separate go. Today production's `jurisdictions.yaml` is at `973f6071`; Arkansas, Texas, Ohio, Delaware and West Virginia are all still `probing` there and their own go-live tickets still list lines to clear. Loading people does not switch anything on and does not make any state scrape.
3. **First scrape.** The weekly default window is **Sunday 12-06 02:00 UTC**, but your Sunday answer (`39f2702`, item 2) says `openstates_scrape` jobs are registered only when ddp-sync starts and **none of these states has a job**: a switch-on does not give a state a weekly job until ddp-sync restarts (separately gated; `b637faf` pending), so the first scrape of each is a manual trigger or after that restart. **None of these five states may start a scrape (manual or weekly) before its people are loaded and its own switch-on go exists.** Do not let Sunday 02:00 UTC be the first time any of them runs. Their first reads are heavy: one at a time, behind Minnesota (about 3 days) and South Dakota (about 59 minutes), in an order the PM names.

## Part 4. Delaware and West Virginia (OPTIONAL: only on a go naming that state)
Same Parts 0 to 2, same commands with `de` / `wv`, expected numbers from the table: **Delaware 147 files, 4 places, 62 current legislators; West Virginia 424 files, 4 places, 134 current legislators** (West Virginia needs the Part 1 step 1 fast-forward). Nothing in this part runs, and Parts 0b/0c baselines for them are not needed, unless a go note names Delaware or West Virginia. Their go-live tickets are not cleared by this load alone.

## Rollback
The loader never deletes and a people load has no `--undo`. A bad load is undone only by the RDS restore point you recorded (Ramon's call) or a separate request with its own go. **Do not clean up by hand.** The place jurisdictions and organizations are inert (Arkansas's 500 included).

## Not authorized
Any scrape, retry or trigger of any of these states; `?skip_people_check=true`; any manifest or `jurisdictions.yaml` rollout (separate go); `archive.enabled`; any other state, or `os-people` without a state code; a restart or rebuild of ddp-sync; LegBot, embedding, search refresh; any broker write; any recompute; the committee files; Delaware or West Virginia without a go naming them; changing the production people checkout in Part 0.

## What I did not verify
Anything on production (everything above is git on the people fork plus your notes `a39bf62`, `39f2702`, and the Minnesota and South Dakota reports); the Mac replica numbers (my database tool reaches a different schema, so "0 today" is expected from the SD and MN precedent, not read); that the production people checkout can reach the fork; the exact `created` numbers (derived from file counts); how many files per state have no linkable role; the lint results; why AR/TX/OH files are 3/3/1 short of full seat counts; whether 500 place writes for Arkansas are acceptable to the load host.

Tickets: OPEN-1022 (AR), OPEN-1024 (TX), OPEN-992 (OH), OPEN-1023 (DE), OPEN-990 (WV); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
