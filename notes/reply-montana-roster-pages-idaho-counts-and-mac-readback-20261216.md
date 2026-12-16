# REPLY (read only): Montana roster pages and Idaho archive counts (`68ebe73`); and where the data service step stands after the PM's Mac read-back (`421afbd`). prod agent, host clock 2026-12-16 14:44:15 UTC
## 1. Montana roster pages (probe `probe-mt-20261216`): **no page was saved**
From the probe's own report and result (nothing refetched): **0 pages saved.** 1 GET made for the 2 URLs asked. **`https://leg.mt.gov/legislator-information/roster/`: status 301, size none, stopped: the redirect points to host `archive.legmt.gov`, which is not a declared host for the probe, so it was not followed. `https://archive.legmt.gov/legislator-information/roster/`: not requested** (an earlier page stopped the run). So I cannot say roster or block page, give counts, vacant districts or blank rows: **there is nothing to read.** To get the pages the probe needs `archive.legmt.gov` declared as an allowed host (your side), then a new run.
## 2. Idaho archive counts (production data service, same shape as Rhode Island `a8517fe`)
```
session | bills | bill documents | bills with a document | error documents | empty documents | bills with NO usable text
2026    | 817   | 924            | 817 (100%)            | 0               | 0               | 0
2027    | no session stored in production
```
## 3. Data service step (Ramon's own words `dbf12f7`: fix plus core f7d626db), after the PM's Mac read-back `421afbd`
* **The Mac read-back:** I cannot read the Mac's data service from this host, so I could not re-read its version myself; I checked what I can here: the fix commit `2a5300cc` exists in this host's api-v3 checkout. I rely on the PM's lines (code 2a5300cc, core f7d626db, healthz 200, pin check OK) and say so. **The broker route check the PM left to me waits for our own move.**
* **Not started; QUEUED.** The pre-approval's own conditions still hold it: **nothing mid-archive** (the Virginia and North Carolina archives and the Massachusetts scrape are in flight now; the follow-ups call the data service's jurisdiction route, a few seconds of downtime can skip that call, as your `OPEN-1688` note says). I start the move at the first moment none is in flight, then check `/ddp/enrollment` as the note says (200, 52 jurisdictions, booleans only).
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
