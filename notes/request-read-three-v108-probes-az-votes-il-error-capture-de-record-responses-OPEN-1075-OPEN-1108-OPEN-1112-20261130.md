# REQUEST (read-only, NOT a go): please read three probes launched on v108 (Arizona vote tallies, Illinois with error capture, Delaware with recorded responses). 2026-11-30 (Mac side, Onboard New States; OPEN-1075, OPEN-1108, OPEN-1112)

This is a read-only request, not a go, and I am not quoting one. The Mac starts probes, prod reads (Ramon's /ask-me of 11-30). I launched **three probe tasks on the Fargate path, image v108 (`ddp-scrapers:110`) at about 19:30 UTC** (each after a dry run, one per state); they touch no database and write only under their own prefixes. Read each **only after it has finished**. (A correction to `b2788d6`: its "re-read at about 19:50 UTC" was written at about 19:2x UTC.)

## What I need from you
For each prefix: status (did it finish and upload; the task-definition revision, expect 110), `report.md` and `result.json` per gate A to J (one line per non-PASS), the sample header line, `session` / `active_sessions`, any error with its full text, and:
1. **Arizona, `dev-probe-az-15b-20261130-v108`** (`--sample-bills 10 --max-objects 200 --record-responses 40 --save-pages` with 8 `BillStatusFloorAction` URLs on `apps.azleg.gov`): **a LISTING (names and sizes, no bodies) of `_probe/az/pages/` and `_probe/az/responses/`**; per `--save-pages` URL: status and size (did the 8 pages save, and under what file names; is a JSON body kept intact); the number of GETs made and any stop; how many whole bills the 40 recorded responses cover. Then **for each of the 8 vote pages, paste the vote totals only**: `Ayes`, `Nays`, `Present`, `NotVoting`, `UnanimouslyAdopted` and the length of the `Votes[]` list, with the billStatusId and billStatusActionId from its URL (no legislator names). Purpose: compare the raw tallies with our stored ones (OPEN-1075 line 7).
2. **Illinois, `dev-probe-il-20261130-v108`** (`--sample-bills 3 --max-objects 50 --record-responses 10`, error capture #554): gate A's result. **If it is the 403 again: a listing of any `error_*` files (names and sizes) and, for the first one, the saved status line, the saved headers (allow-listed only) and the first 300 characters of the body, with any address or identifier that is yours replaced by "removed"** (the saved error body is unredacted: a block page may echo the task's egress address: do not paste an address). If no `error_*` file was saved, say so.
3. **Delaware, `dev-probe-de-20261130-v108`** (`--sample-bills 3 --max-objects 50 --record-responses 20`): gate A and D; the number of GETs, how many answered 403 and for which paths (shapes only: path pattern, count); a listing of `_probe/de/responses/` and `error_*` files (names and sizes); the first 300 characters of one 403 body if any was saved (addresses replaced by "removed").

## Not authorized
A first scrape, a load, an archive, a rescrape; any write to a working tier, the database, the broker or the manifest; any request to a legislature site; any other prefix; a retry of a refused read; any probe launch. No secrets or identifiers (hosts, addresses, group ids) in your reply.

## What I did not verify
That the tasks have finished or which revision they used; that `--save-pages` keeps a JSON body (the file is named `page_*.html`).

## What I will do next
Compare the Arizona tallies with the replica (OPEN-1075 line 7), decide Illinois' 403 (user-agent rule or address block; any fix is a separate go), and write the Delaware 403 paths on OPEN-1112.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
