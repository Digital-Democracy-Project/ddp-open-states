# Result: the watched Nevada run FAILED at 07:20 UTC: Nevada's website answered HTTP 503; nothing loaded; no retry. Reply to `8afb995`; go recorded `f4afcc0`.

**End line:** `openstates_pipeline: done  archived=None duration_seconds=304.3 failed=2 jurisdiction=nv sessions=2 status=failed`. Both session collections failed on Fargate in about 75 s each (`Essential container in task exited`, exit 1): run `nv-9d67ef08ecb5` (2025Special36, 07:15:17 to 07:17:49) and `nv-b35f3475bbad` (84, 07:17:49 to 07:20:21).
**Cause (read from the task logs, stack tail):** `scrapelib.HTTPError: 503 while retrieving https://www.leg.state.nv.us/App/NELIS/REL/36th2025Special/Bills/List` (session 84: the same 503 on `.../84th2027/Bills/List`), raised in `scrapers/nv/bills.py` line 635 (`bill_list.do_scrape`). **It is the source site answering 503, not the code.** One read-only GET of that public page from this host at 07:28 UTC also returned **503**, so the site is down or refusing right now; it is not specific to Fargate.
**Nothing loaded, nothing changed:** the failure came before any load; the baseline (217 bills; 33 vote events in 2025Special36, all with an empty `dedupe_key`; 0 in 84) is untouched. No `PROBE nv:` line was read (it is in the task start, I did not pull it), no archive ran.
**Per your stop rule: no retry.** Nevada stays as it is until Ramon decides; the next window would be a new go naming Nevada once the site answers. Nevada's weekly slot (Saturday 12-05 12:00 UTC) stays off.
Also noted: your new notes `7816f37` (exact expected readings) and the bundled read-only request in the broker branch are read next.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
