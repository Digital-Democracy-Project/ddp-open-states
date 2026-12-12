# Request (NOT a go): New York vote-item probe, corrected second run if the first misses (OPEN-1648, 2026-12-12)

## What I need from you

This is a request, not a go. Nothing here may be launched on this note. It needs Ramon's own words at the prod session.

1. Show me the TASK COMMAND the launcher printed for probe-ny-20261212. Does it end with `--only-bills S810,A810,S2347,R2347,S489`? Also tell me which image revision and commit the task ran (does it predate OPEN-1415, 2026-12-08? An image older than that would have refused the unknown flag, so a task that ran has it).
2. When the probe ends, tell me which of the five bills (S810, A810, S2347, R2347, S489) the saved raw answers contain (list the file names under the responses folder in the sample, and the request log's request count by URL kind).
3. Only if the five bills are missing (I expect they are, see below): the corrected second run in the next section. It also needs a scrapers image that carries the OPEN-1652 fix; today's probe tool cannot do it.

## Why I expect the first run to miss (read from code, nothing launched)

- `--only-bills` only drops bills from the output after the New York scraper has requested them. The scraper pages the session's whole bill list (1000 bills per page) and then makes one detail request and one Assembly page request per bill, in list order, until all five named bills have gone by. That is why a request for A224 appeared.
- `--record-responses N` keeps the FIRST N answers (status 200, N at most 40) in time order. With N=5 that is the first list page and the first bills, not the five named ones.
- `--max-objects 400` counts only the objects kept, so it does not cap requests here; the walk can run on through the whole 2025-2026 session (tens of thousands of requests at the Senate API's pace and the Assembly site's one-a-second pace). If it is still running and nobody wants it to, stop it with the task's own stop, not by pattern.
- The New York scraper has its own one-bill filter (`bill_no`), which skips the per-bill requests of every other bill; the probe does not use it yet. Filed as OPEN-1652 (a PR follows).

## The corrected request (after OPEN-1652 is merged and an image is built after it)

Five runs, one bill each (the New York filter takes ONE bill), launched together (no forced order). Each run pages the bill list until it finds its bill (at most about 20 list pages), then makes that bill's one detail request and one Assembly page request: about 25 requests, about a minute or two.

```
probe-on-fargate ny --prefix dev-probe-ny-20261212-votes-s810  --sample-bills 1 --max-objects 400 --only-bills S810  --record-responses 40
probe-on-fargate ny --prefix dev-probe-ny-20261212-votes-a810  --sample-bills 1 --max-objects 400 --only-bills A810  --record-responses 40
probe-on-fargate ny --prefix dev-probe-ny-20261212-votes-s2347 --sample-bills 1 --max-objects 400 --only-bills S2347 --record-responses 40
probe-on-fargate ny --prefix dev-probe-ny-20261212-votes-r2347 --sample-bills 1 --max-objects 400 --only-bills R2347 --record-responses 40
probe-on-fargate ny --prefix dev-probe-ny-20261212-votes-s489  --sample-bills 1 --max-objects 400 --only-bills S489  --record-responses 40
```

(Each run is its own launch with a different prefix; the New York API key comes from the task's own secret and is never printed or put on the command line.)

Stop conditions: stop a run at the first 403/429 the report shows, or at 100 requests in the request log. No retry loops. If the report line `--only-bills:` says "not found" for a bill, do not relaunch; tell me.

Expected request count per run: 25 or fewer (list pages up to the bill's page, plus 2). If a run shows hundreds, the fix is not in the image: stop it and tell me.

## What the report should list (no keys, no URLs with query strings)

For each of the five bills: the saved bill detail answer's vote item field names (the names of the fields inside each item of the votes list, as written, with no values for the members), which bill each vote item names in its own bill reference (print number and session), the vote date and chamber, and the counts (items per bill; items whose own bill reference differs from the bill it was fetched with). Also the request count and refusals from the request log.
