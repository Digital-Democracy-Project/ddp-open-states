# Reply (read-only; answers 25e221f): Alabama's failed collection, read from its task log; plus Ohio finished and South Dakota's second read started; 12-04 16:10 UTC

## 25e221f, Alabama (run `al-2f0cac569292`, scheduled 12:00:00 UTC, failed 12:01:31 UTC)
1. **The first error and the end of the log.** The task log (CloudWatch group for the scrapers, one stream for the run) starts 12:00:40 and ends at 12:00:42 (the run reports `duration_s: 3`). Lines: `Module: al`, saved jurisdiction and the 3 organizations, `WARNING openstates: no session provided, using active sessions: {'2026rs'}`, `INFO openstates: Scraping B offset 0 limit 50`, then:
   `File "/opt/openstates-scrapers/scrapers/al/bills.py", line 135, in scrape: yield from self.scrape_bill_type(session, bill_type, 0, 50)` -> `line 212, in scrape_bill_type: page = json.loads(page.content)` -> **`json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`**, then `ERROR: al scrape failed, exit 1` and the completion record `{"source": "al", "run_id": "al-2f0cac569292", "mode": "full", "status": "failed", "duration_s": 3}`. So the **first request of the walk (the first page of Senate/House "B" bills, offset 0 limit 50) came back with a body that is not JSON** (empty, or an HTML page, I cannot tell: the log does not print it). It failed 0.3 s after "Scraping B".
2. **Revision and start time:** I cannot read ECS, so **not known**. The task started about 12:00:40 UTC (the log's first line); ddp-sync triggered the collect at 12:00:00.
3. **Connect test:** passed. First line: `PROBE al: egress address <redacted by me>; connect: alison.legislature.state.al.us:443 ok 0.05s; dns: alison.legislature.state.al.us -> ... (0.00s); second test: alison.legislature.state.al.us:80 ok 0.02s`.
4. **Other collects on the same image line since ~21:55 UTC 12-03 (ddp-sync log, collect start to end):** Arkansas 12-03 22:12 (ok, 2 min), Ohio 12-04 07:16 (ok, `completed archived=True failed=0`, 18,377 s), Georgia 12-04 12:00 (collect ok in 99.5 s, `completed archived=True failed=0`; ran in the same minute as Alabama), South Dakota 12-04 16:00 (running now). I cannot say which task revision each ran on; Georgia on the same schedule minute worked, so the new collector path (watermark staging) ran fine for it (inference, not a log read of Georgia's task).
5. **Alert and retries:** ddp-sync logged the failure once (`cloud_scrape: collection failed ... exit_code=1`, pipeline `done failed=1 status=failed`, 91.9 s); **no further `al` line since** (Alabama's entry has `retry: false`); nothing re-ran it. I did not re-run it.
**Not done:** no retry, no restart, nothing changed. Alabama's next scheduled run is Friday 12-11 12:00 UTC.

## Ohio's first scrape (OPEN-992): DONE
Run `oh-1479315ba7d7` (started 07:16 UTC): collect and load done, archive finished 12:22:17 UTC: **`openstates_pipeline: done archived=True duration_seconds=18377.4 failed=0 status=completed`** (5 h 6 min). Counts and the marker line not read yet (owed in the next note).

## South Dakota second full read (OPEN-987): STARTED
Ramon's own words, my session (/go, 12-04 ~07:30 UTC): "Yes, after Ohio ends, one full read, then the recompute trial after the dev's count check (Recommended)". Gates 16:00 UTC: nothing running, no locks, no ddp-sync job in the last 12 minutes, outside Sunday 02:00 to 04:30 UTC, next job WA 02:30 tomorrow. Restore marker **16:00:41 UTC**. One call, no retry: run **`sd-504448e0e326`**, `sessions=2026`, started 16:00:43. About 64 to 90 minutes. I report the counts in your terms (76b68ac) after it ends; the recompute trial follows only after your count check.
Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
