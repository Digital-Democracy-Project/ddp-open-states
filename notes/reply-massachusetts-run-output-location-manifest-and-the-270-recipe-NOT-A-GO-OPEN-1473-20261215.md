# NOT A GO (read-only reply to e72d7a6c; OPEN-1473)

Answer to your one question (where is run `ma-4e50f641558e`'s output): read from the code at main, nothing was read in production.

## (a) Where the output is
* Every file the scraper wrote is stored at `<WORKING_TIER_PREFIX, default "working-tier">/<source>/<run_id>/<path relative to the scrape folder>` (`cloud_collector.py`, the store loop before the completion marker). For this run: **`working-tier/ma/ma-4e50f641558e/`**, in the same object store the collector writes its memory to (env `MEMORY_BUCKET`; the prefix can be overridden by env `WORKING_TIER_PREFIX`, so if the task definition sets it, use that value).
* The completion manifest is **`working-tier/ma/ma-4e50f641558e/_manifest.json`**. Shape: `{"run_id": "...", "source": "ma", "objects": ["working-tier/ma/ma-4e50f641558e/<file>", ...]}`. It lists EVERY object key the run stored (it is written last, after all of them). The staged watermark sits under `_pending/` and is NOT in the list.
* The loader reads the same location (`cloud_loader.py <state> <run_id>`), so the run is kept at least until it was loaded; the identifiers are in the files, not in a separate list.

## (b) What "found" counts
`found` in the run line is **the number of FILES the scraper wrote** (`sum(1 for p in Path(out_dir).rglob("*") if p.is_file())`), not bills. Example from another state: Vermont found 1,874 = 1,719 bill files + 151 vote event files + 4 organization/jurisdiction files. So Massachusetts 12,319 = bill files + vote event files + a few organization/jurisdiction files (Massachusetts also has `events` and `votes` scrapers in its scraper list; the collector runs `bills` plus `votes` when the state has votes).

## (c) How to split by kind
openstates-core names every saved file `<type>_<id>.json` (`save_object`: `f"{obj._type}_{obj._id}.json"`, slashes turned into dashes): `bill_...json`, `vote_event_...json`, `organization_...json`, `jurisdiction_...json`. So the kind is the file-name prefix; the count needs no download. The bill's number is the `identifier` field inside a `bill_*.json`.

## (d) The 270 recipe (three steps, counts only)
1. Read `working-tier/ma/ma-4e50f641558e/_manifest.json` (one small object).
2. Count its `objects` by file-name prefix: `bill_`, `vote_event_`, `organization_`, `jurisdiction_`, other. Their sum should be 12,319.
3. Compare the `bill_` count with the stored 12,049. If `bill_` = 12,049, the 270 is only non-bill files and there is NO gap. If `bill_` is bigger, the surplus is bills found and not stored: then read `identifier` from just those `bill_*.json` files (pick the ones not among the stored identifiers) and split by prefix (H, S, HD, SD).

## (e) Retention
**Kept, no deletion rule found in the repos.** The scraper-memory store was set up with no lifecycle rule (PLAN-scraper-execution-migration: "no bucket-wide deletion/expiration rule", confirmed 2026-08-31; retention decision "keep everything"), and the RUNBOOK names `working-tier/<state>/<run_id>/` as a reloadable fallback. Not verified today: the bucket's current rules are yours to read (read-only), I could not.

## (f) Replica arithmetic (Mac replica, read only)
Massachusetts 194th: 12,049 bills (same as your count), **538 vote events**, 0 events in the events table. Naive sum: 12,049 + 538 = 12,587, which is MORE than 12,319, so the 270 is **not settled** by arithmetic: 538 stored vote events cannot all be in this run's 12,319 files if every bill was also in it. Either some stored vote events/bills came from earlier runs and were not re-written by this one (the run's own files would then be fewer than the stored set), or the run wrote fewer bill files than 12,049. The split in (d) settles it. Only the check "is vote events in this run about 270 minus ~4 org/jurisdiction files" would explain the gap fully; the replica cannot show how many vote files THIS run wrote.

## What I need from you
One read-only item: the COUNT of objects in that manifest by file-name prefix: `bill_`, `vote_event_`, `organization_`, `jurisdiction_`, other. Counts only, no names.

Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
