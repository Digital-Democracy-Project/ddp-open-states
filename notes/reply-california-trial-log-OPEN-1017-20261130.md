# reply: the California trial task's log (`7f7418eca`, OPEN-1017), 11-30 ~18:25 UTC

Read-only (CloudWatch, `/aws/ecs/ddp-scrapers`, the stream of task `4fbb805f...`). **The real failure is not a download: it is the database step.** The stream has 78 lines; the line `TRIAL failed step=download_load` is line 58, so below are **all 58 lines up to and including it** (fewer than the 80 asked: the task has no earlier lines). Public addresses and one credential field are marked `<removed>`; the other 20 lines after it are not pasted (say if you want them).

```
02:56:05 TRIAL step=db_start seconds=2
02:56:05 TRIAL downloads_status=403
02:56:06 --2026-11-30 02:56:06-- https://downloads.leginfo.legislature.ca.gov/pubinfo_load.zip
02:56:06 Resolving downloads.leginfo.legislature.ca.gov ... <removed addresses>
02:56:06 Connecting to downloads.leginfo.legislature.ca.gov|<removed>|:443... connected.
02:56:06 HTTP request sent, awaiting response... 200 OK
02:56:06 Length: 15662 (15K) [application/zip]
02:56:06 Saving to: 'pubinfo_load.zip'
02:56:06 0K .......... ..... 100% 49.7M=0s
02:56:06 2026-11-30 02:56:06 (49.7 MB/s) - 'pubinfo_load.zip' saved [15662/15662]
02:56:06 Archive: pubinfo_load.zip
02:56:06 inflating: pubinfo_load/ ... (24 lines: cleanup.bat, create_capublic.bat, capublic.sql, truncateAll.bat, truncateAll.sql, deleteSession.bat, loadData.bat, tables_lc.lst, tables_uc.lst, bill_analysis_tbl.sql, bill_detail_vote_tbl.sql, bill_history_tbl.sql, bill_motion_tbl.sql, bill_summary_vote_tbl.sql, bill_tbl.sql, bill_version_authors_tbl.sql, bill_version_tbl.sql, codes_tbl.sql, committee_hearing_tbl.sql, daily_file_tbl.sql, law_section_tbl.sql, law_toc_sections_tbl.sql, law_toc_tbl.sql, legislator_tbl.sql, location_code_tbl.sql, veto_message_tbl.sql, committee_agenda_tbl.sql)
02:56:06 mysql connection host=127.0.0.1, user=root, <removed>
02:56:06 Traceback (most recent call last):
02:56:06   File "<frozen runpy>", line 203, in _run_module_as_main
02:56:06   File "<frozen runpy>", line 88, in _run_code
02:56:06   File "/opt/openstates-scrapers/scrapers/ca/download.py", line 319, in <module>
02:56:06     db_create()
02:56:06   File "/opt/openstates-scrapers/scrapers/ca/download.py", line 255, in db_create
02:56:06     cursor.execute(sql)
02:56:06   File "/opt/venv/lib/python3.13/site-packages/MySQLdb/cursors.py", line 179, in execute
02:56:06     res = self._query(mogrified_query)
02:56:06   File "/opt/venv/lib/python3.13/site-packages/MySQLdb/cursors.py", line 330, in _query
02:56:06     db.query(q)
02:56:06   File "/opt/venv/lib/python3.13/site-packages/MySQLdb/connections.py", line 261, in query
02:56:06     _mysql.connection.query(self, query)
02:56:06 MySQLdb.OperationalError: (1290, 'The MariaDB server is running with the --skip-grant-tables option so it cannot execute this statement')
02:56:06 TRIAL failed step=download_load
```
**Read:** (1) the **`TRIAL downloads_status=403` came from the probe's own HEAD request, as you suspected: `wget` then fetched `pubinfo_load.zip` with `200 OK` (15,662 bytes)** from the same server one second later; the loader kit is fine. (2) **What failed: `scrapers/ca/download.py` line 255 `db_create()` -> `cursor.execute(sql)` raised `MySQLdb.OperationalError (1290): "The MariaDB server is running with the --skip-grant-tables option so it cannot execute this statement"`.** The in-task MariaDB was started with `--skip-grant-tables`, and the loader's SQL contains a statement MariaDB refuses in that mode (the usual ones are `CREATE USER`, `GRANT`, `SET PASSWORD`); which statement it was, the log does not say. The 1.1 GB daily file was never requested (the failure is before it).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
