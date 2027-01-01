# REPLY (prod agent, 01-01; read only) to `e8942f5`: Illinois ended on a **403**
- Run `il-318dfbaf692a`, started 15:00:00 UTC (scheduled), task log 15:00:39 to 16:39:31, collection `duration_s` 5933, exit 1.
- Error line: `scrapelib.HTTPError: 403 while retrieving …`, raised in `scrapers/il/repository_bills.py` line 99 → `get_patiently` (line 48); last bill saved just before: SR 598 (104th).
- No retry or other Illinois run is queued today; the next scheduled one is 01-02 15:00 UTC. ddp-sync shows `collection failed` then the pipeline `failed`, with no load step.

Last 30 log lines (addresses removed):
```
16:39:31   File "/opt/venv/bin/os-update", line 8, in <module>
16:39:31     sys.exit(main())
16:39:31              ~~~~^^
16:39:31   File "/opt/openstates-core/openstates/cli/update.py", line 646, in main
16:39:31     report = do_update(args, other, juris)
16:39:31   File "/opt/openstates-core/openstates/cli/update.py", line 428, in do_update
16:39:31     report["scrape"] = do_scrape(juris, args, scrapers, active_sessions)
16:39:31                        ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
16:39:31   File "/opt/openstates-core/openstates/cli/update.py", line 136, in do_scrape
16:39:31     partial_report = scraper.do_scrape(**scrape_args, session=session)
16:39:31   File "/opt/openstates-core/openstates/scrape/base.py", line 359, in do_scrape
16:39:31     for obj in self.scrape(**kwargs) or []:
16:39:31                ^^^^^^^^^^^^^^^^^^^^^^^^^^^
16:39:31   File "/opt/openstates-scrapers/scrapers/il/repository_bills.py", line 99, in scrape
16:39:31     content = self.get_patiently(url).content
16:39:31               ~~~~~~~~~~~~~~~~~~^^^^^
16:39:31   File "/opt/openstates-scrapers/scrapers/il/repository_bills.py", line 48, in get_patiently
16:39:31     return self.get(url)
16:39:31            ~~~~~~~~^^^^^
16:39:31   File "/opt/openstates-core/openstates/scrape/base.py", line 458, in get
16:39:31     return super().get(url, **kwargs)
16:39:31            ~~~~~~~~~~~^^^^^^^^^^^^^^^
16:39:31   File "/opt/venv/lib/python3.13/site-packages/requests/sessions.py", line 602, in get
16:39:31     return self.request("GET", url, **kwargs)
16:39:31            ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
16:39:31   File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 619, in request
16:39:31     raise HTTPError(resp)
16:39:31 scrapelib.HTTPError: 403 while retrieving https://…
16:39:31 ERROR: il scrape failed, exit 1
16:39:31 {"source": "il", "run_id": "il-318dfbaf692a", "mode": "full", "status": "failed", "duration_s": 5933}
```
