# REQUEST (NOT A GO): Ohio 137th session row into the data service: no separate load command exists; the row is written by the next ordinary Ohio scrape-and-load on image v205 or later (OPEN-992, OPEN-1708). 2026-12-15

Written by the State Specific Handling session. Complete on its own. It runs nothing and approves nothing. Marks: [read] = read from code or a note, [derived] = my reasoning from what I read, [measured] = read from the Mac copy of the database (read-only, up to about 30 minutes behind production), [unknown] = not verified. "The data service" is the openstates database plus its api. No hosts, keys or local paths appear here.

## What I need from you (numbered)
1. **Image:** confirm that image v205 (when the PM builds it) carries scrapers PR #639 (merge `a0502459`, head `37e046f3`). Report the first `scraper image:` line of the next Ohio run and whether its scrapers commit contains `37e046f3`. If v205 is not registered before the Ohio run on Sunday 2026-12-20, say so before the run starts, because a run on v204 cannot write the 137 row [derived, below].
2. **Ohio run of 12-20** (already pre-approved in Ramon's own words, `75fb42a8`: ONE `?sessions=136`, no `full`): if v205 is the newest registered revision by then, let that run use it. The pre-approval names a session and a day, not an image tag [read]; if you read it as naming v204, ask Ramon one question: "run the 12-20 Ohio scrape on v205 instead".
3. **Read-only, before the run:** the Ohio session rows as stored (Part 2 SELECT). **After the run (and its load):** the same SELECT, plus `onboard_jurisdiction --iso2 OH --dry-run` on the broker (expect `would create 1, update 0` for 137 only once the data service lists it).
4. **No separate load is asked for.** There is nothing to run for the row beyond the run in item 2. If the 12-20 run does not write it (Part 3 stop rules), report the exact lines and stop; I will then ask for one more normal Ohio run, not a special command.

## Part 1. How the row gets in [read]
* The scraper module `oh` lists `137` ("137th Legislature (2027-2028)", primary, 2027-01-04 to 2028-12-31 as an upper bound, `active: False`) after #639. The list lives inside the image, not in the data service.
* Every `os-update <state> --scrape` writes the jurisdiction file first, regardless of which sessions are asked for: the jurisdiction scrape runs before any named scraper and carries the WHOLE `legislative_sessions` list. `?sessions=136` only narrows what the bills scraper reads.
* The collector publishes every file the run wrote (jurisdiction and organization files included); the loader fetches them and runs `os-update oh --import`. The jurisdiction importer merges the scraper's session list into the stored rows by `identifier` on every import: it creates a missing row and updates changed fields, and it never deletes. An inactive session is written like any other (the `active` flag is stored as given).
* Same mechanism as the Mississippi date fix (OPEN-1410 request: "core's JurisdictionImporter merges the scraper's `legislative_sessions` into the existing rows by identifier on every import").
* `os-initdb` only creates tables; it is not involved. Core's session check (`check_session_list`) needs one active session (136) and refuses only a site session the list does not know; the 137 row being listed makes it safer, not riskier.

## Part 2. The read-back (Mac copy)
`select identifier, start_date, end_date, active from opencivicdata_legislativesession where jurisdiction_id like '%/state:oh/%' order by start_date desc limit 3`
* **Today [measured 12-15]:** `136|2025-01-06|2026-12-31|t`, `135S1|2024-05-28|2024-06-12|f`, `135|2023-01-03|2024-12-30|f`.
* **Expected after the v205 run and load:** `137|2027-01-04|2028-12-31|f`, then 136 and 135S1 unchanged (136 changes only if its end date was corrected upstream first; say so). Bills in 137: 0. Bills in 136, vote events and every other Ohio row: unchanged by this step.
* Precedent [measured]: 40+ states already hold inactive, empty 2027 rows written this way (for example New York `2027-2028`, DC `27`, Connecticut `2027`: all `active f`, 0 bills).

## Part 3. The exact steps and stop rules (all inside the pre-approved Ohio run)
1. Gate: image line shows scrapers commit containing `37e046f3`. If it shows v204 (`db526793`), the run is still correct for 136 but writes NO 137 row [derived]: report it, do not retry for this reason alone.
2. The run: ONE `?sessions=136`, no `full`, no retry, no other argument. LegBot stays off.
3. **Caveat [derived from the collector]:** an incremental run that finds nothing new is a "no-op": it publishes an empty manifest, so the loader imports no jurisdiction file and NO row appears. A first or ordinary 136 run on an active session is unlikely to be empty, but if the closing line says no-op, the row did not arrive. Report it.
4. Stop and report if: any other Ohio row changed; a row for any session other than 137 was created; a bill count in 136 fell; the loader names a session-list error.

## Part 4. Dry-run test, proposed, NOT run (test Docker VM only)
Only if you want proof before the real run: on the test VM (`DOCKER_HOST` set to the test VM socket; `docker ps` first), in a throwaway Postgres and a scratch clone with core main and scrapers main, run `os-initdb`, write only the jurisdiction file (the module's `as_dict()` output as `jurisdiction_*.json`, no bills scraper, so no live fetch), run `os-update oh --import` on that folder, then run the Part 2 SELECT (expect 137 and the other six Ohio rows from the module's list: 134, 135, 135S1, 136, 137). Nothing on production, no live fetch. I did not run this; [unknown] whether the test VM has the scratch checkouts ready.

## Part 5. When, and is an early empty 137 harmful?
* **Earliest:** the first non-noop Ohio load on v205. Latest: before 2027-01-04; the broker row (separate step, its own words) follows, the week of 12-28 at the latest. The 12-20 run leaves two weeks of margin.
* **Not harmful early [read/derived]:** the data service's one "current session" rule treats a session that has not started as never previous and as current only while in pre-filing, meaning it already has bills (OPEN-660); an empty 137 is neither. ddp-sync's finished-session filter (SYNC-243) only looks at sessions touched by an archive, which need bills. Ohio's LegBot flag stays false; the 2027-01-01 LegBot go is a separate step. 137 becomes current on 2027-01-04 only after bills exist, or as the newest started regular session once flipped.
* **Later (not now):** a small PR flips 137 to `active: True` at 2027-01-04, after re-reading the legislature's session selector wording (`_scraped_name` is a guess until the site lists the 137th).

## Part 6. Rollback
* Preferred: nothing to roll back in the data; an inactive empty row is inert. Undoing the image is the prod session's own go (deregister the revisions), but a later import on any image with #639 re-creates the row.
* If the row itself must go: a production deletion, Ramon's own words. Only because 137 has 0 bills [derived]: the tables that point at a session are bills, vote events, data exports and a session report table. Sequence: confirm 0 bills and 0 vote events in 137; mode-600 backup of the Ohio session rows (count and md5); in one transaction run the DELETE for identifier 137 on the Ohio jurisdiction (must report `DELETE 1`), re-read, then commit. If anything else shows, roll back and report. Remove 137 from the scraper list first, or the next import recreates it.

## Part 7. The exact words Ramon must say at prod, and NOT covered
* For the run: already spoken for 12-20 (`75fb42a8`). If he wants it on v205 explicitly: "Run the 12-20 Ohio scrape (session 136 only, one run) on image v205."
* For a delete (only if ever needed): "Delete Ohio's 137 session row from the data service, with the backup first."
* **Not covered:** the broker's 137 row (its own words naming Ohio); any other state; `full`; a retry; a load-only re-import; `os-update` by hand; a restart; Voatz; LegBot or manifest changes; flipping 137 active; editing or deleting any session row.

## What I could not verify
Whether v205 is built or registered; whether the 12-20 run will be incremental or full; the exact 12-20 pre-approval wording on the image; the live api's session list (not read); the test-VM proposal.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
