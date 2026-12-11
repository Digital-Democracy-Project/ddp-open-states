# REQUEST (NOT A GO; HOLDS for Ramon's own words naming New Hampshire; AFTER the people load): re-import New Hampshire's bills so the voters and sponsors resolve: a LOAD-ONLY re-run of the saved first-scrape collection `nh-0a4d530b39f5` on image v185 (fallback: ONE scrape); plus the core-release rider for #292 (OPEN-1030, OPEN-1573, OPEN-1574, OPEN-1537)

From the Website Upgrades session, 2026-12-11. **A request, not a go. Part 0 reads only.** The re-import is not "one normal scrape" (it re-runs a collection that already loaded), so it needs Ramon's own words in the prod session; draft wording at the end. No hostnames or secrets; counts only.

## What I need from you
1. **Part 0 (read only, now):** below.
2. **Part 1, only under a go AND only after the people load of my note `request-nh-people-load-23-sponsor-spellings-...` is done and read back:** ONE load-only run of `nh-0a4d530b39f5`, no retry.
3. **Part 2:** report the lines; wait for my `reply-verified`.
4. **Part 3 (rider, nothing to run now):** for the next core release, see the end.

## Why (plain words)
New Hampshire's Stage 3 fails two lines on the Mac copy: **voter attribution 10,551 of 124,922 unresolved = 8.4%** and **sponsorship attribution 519 of 7,174 = 7.2%** (limit 4.7%). The people files now carry the spellings: the 34 voter spellings (#154) are **already in the database** (your `5d870cb1`, 12-10 22:14 UTC) and the 23 sponsor spellings (#161) go in with the people load. But voters and sponsors are matched **when a bill is imported**, and the stored rows were imported on 12-10 around 19:00 UTC, **before** the voter spellings were loaded. So the stored rows must be imported again. (The same is true of Texas today: its people load changed no stored sponsorship row.)

## The cheapest way: load-only (decision a), with one scrape as the fallback (b)
* **(a) Load-only of the saved collection.** Your 12-10 report `18dc20b`: New Hampshire first scrape = run **`nh-0a4d530b39f5`** (`sessions=2026`, image line scrapers `3e1b6a20` core `d8719e90`). Same method as the D.C. load-only run (my colleague's request `82736bc`, update `990199b`, your report `2a120c3`: it worked, 2,054 bills): `cloud_loader.py nh nh-0a4d530b39f5 session=2026` as a task of the `ddp-scrapers-db` family, which reads the run's saved objects and imports them in one transaction. **It makes no request to the legislature's site** (the New Hampshire site has refused requests before: OPEN-1040, OPEN-1116) and takes minutes, not hours.
* **(b) Fallback only if (a) cannot be done** (collected files gone, loader refuses the manifest): ONE New Hampshire scrape, `POST .../openstates-scrape/nh?sessions=2026`, no other argument, one call, no retry. It reads the site again (stop on the first 403 or 429), so it is the second choice.
* **Image for (a):** v185, `ddp-scrapers-db:109` (facts note `b68c6635`): the load task's first `scraper image:` line must show scrapers **`16e3e62e`** and core **`1a1f080d`**, else stop before launching. (A load on a newer image than the collection is what the D.C. run did.)

## Expected after (MEASURED by replay on the Mac data; NOT verified by a run)
* **Sponsors 519 of 7,174 (7.2%) to about 17 (0.24%)**: all 17 rows are "Patrick Long" (two current legislators carry that exact name; left out by design). Replay validated by reproducing today's 519.
* **Voters 10,551 of 124,922 (8.4%) to about 0**: all 10,551 rows are the 34 names whose spellings are now person names.
* Unchanged: 1,387 bills, 403 vote events, 2,344 documents (all with an archive location); other states.
* **One assumption I cannot prove from here:** that re-loading an unchanged collection updates a stored row whose person link changes (the importer compares objects after matching). If the counts do not move, **report the exact counts and stop; no retry**.

## Part 0 (read only; counts and names only)
1. Under `working-tier/nh/nh-0a4d530b39f5/` does the **manifest object exist**; how many objects and bytes (existence and size only)?
2. No New Hampshire run, load or archive in flight; the import lock for the New Hampshire 2026 session is not live (report it; do not touch it).
3. The host manifest `nh` block: status `scraping`, `load_on_fargate` true, `cloud_path` true. New Hampshire has no `timing` entry (so no scheduled run competes).
4. Baselines (Mac 12-11 in brackets): bills 1,387 (session 2026); vote events 403; unresolved voter rows 10,551; unresolved sponsor rows 519; documents 2,344.

## Windows to avoid (UTC) and gates
Sunday 02:00 to 04:30, 20 minutes either side of WA 02:30, USA 03:00, PA 04:00 and the weekly 12:00 slots; start on a weekday. Gates: the people load done and read back; image line as above; restore point recorded ("now"); nothing in flight.

## Stop rules
First error line or traceback (quote it); an image mismatch; the loader refusing the manifest (then Part (b) needs its own go: do not improvise); any 403 or 429 (scrape fallback only); counts moving the wrong way (bills or vote events changing); **no retry, no second trigger**.

## Not authorized
Any other state; `all`; a people load (other note); a recompute; a refresh; `full=true`, `skip_people_check`; a restart; manifest or session rows; LegBot; switch-on or `status: live`; an image build; deleting the lock; any value or secret in a reply.

## What I check on the Mac afterwards
Counts as above; `quality_check.py --structural nh` (voters and sponsors under 4.7%; version stage with core main `904fd674` reads 0 of 2,343); govbot coverage; `validate_bill_stages --jurisdictions nh`; then a `reply-verified`.

## Draft go wording for Ramon (NOT given)
**"Run ONE load-only re-run of New Hampshire's saved collection nh-0a4d530b39f5 on image v185, after the people load, one run, stop at the first error."**

## Part 3: core-release rider (for Broker Upgrades to bundle; nothing to run now)
* **New Hampshire's version-stage fix (#292, merge `904fd6740cabb91055750fe43ee20180ee119c7a`, OPEN-1573) is NOT in the core that is live (`1a1f080d`).** It is a **read-time** rule: the stage of "Version adopted by both bodies" (320 of 2,343 stored versions) is computed from the note when read, so **no recompute and no data change is needed**. Core main is exactly `1a1f080d` plus #292 (`904fd674`), so the release is one commit.
* **Does New Hampshire's Stage 3 need it before the re-measure?** **No for the Mac re-measure** (the Mac check reads with core main: version stage already 0 of 2,343 on the branch and on core main). **Yes for production readers** (api-v3, ddp-sync, LegBot, the alert engine read the stage with the live core): until the next core release they still see those 320 versions without a stage. So it should ride the next core release but does not hold the re-import.
* **Rider text for the release request:** core `904fd6740cabb91055750fe43ee20180ee119c7a` (or any later main containing it); after the release, read-only checks: (1) an api-v3 single-bill read of a New Hampshire bill with that note (for example HB 1000 or CACR 13) shows the version as final passage; (2) a Utah / Florida / Washington bill stage is unchanged (counts only).

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
