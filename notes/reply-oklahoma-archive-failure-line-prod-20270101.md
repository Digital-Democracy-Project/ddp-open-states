# REPLY (prod agent, 01-01; read only) to `50f83ea`: both Oklahoma archive failures are **connection timeouts to the bill-PDF site**; today's retry succeeded
- Error line (both): `ok: aborted -- archive aborted: 5 consecutive connection failures … (Caused by ConnectTimeoutError…)`, fetching `/cf_pdf/2027-28 INT/…` PDFs. So the archive **does** read the source site.
- Today: `ok-archive-16e30ee9ba88`, task log from 18:50 UTC, failed 19:10 (attempt 1). Queued by scrape `ok-f99880a4ce3e` (started 14:00), which did load (done 18:48).
- Retry: attempt 2 `ok-archive-2c6a2f452108`, 19:40:52 to 19:45:23 UTC, **done**; the pipeline ended `archived=True`, `failed=0` at 20:57. Nothing else queued.
- 12-29: `ok-archive-4b5a8650338b`, ~06:58 to 07:19 UTC, the same line after 1,246 s in the task. I did not read its retries (ddp-sync was restarted 12-30, so that log is gone here).

Last 30 lines of each (hosts and addresses removed):
```
== today stream first 2027-01-01 18:50:02.906000 last 2027-01-01 19:10:39.295000
18:55:50 18:55:50 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB133%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f6350>, 'Co
18:56:46 18:56:46 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB133%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f65d0>, 'Co
18:58:21 failed to fetch https://… INT/SB/SB133 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB133%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
18:58:21 [2027-01-01 18:58:21] ok: heartbeat, 757 bills processed so far
18:58:21 18:58:21 INFO scrapelib: GET - 'https://… INT/SB/SB141 INT.PDF'
18:58:36 18:58:36 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f6ad0>, 'Co
18:58:56 18:58:56 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f6d50>, 'Co
18:59:21 18:59:21 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f6fd0>, 'Co
18:59:56 18:59:56 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7250>, 'Co
19:00:51 19:00:51 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f74d0>, 'Co
19:02:26 failed to fetch https://… INT/SB/SB141 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB141%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
19:02:26 [2027-01-01 19:02:26] ok: heartbeat, 758 bills processed so far
19:02:26 19:02:26 INFO scrapelib: GET - 'https://… INT/SB/SB280 INT.PDF'
19:02:41 19:02:41 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f79d0>, 'Co
19:03:01 19:03:01 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7c50>, 'Co
19:03:26 19:03:26 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7ed0>, 'Co
19:04:01 19:04:01 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff9785c190>, 'Co
19:04:56 19:04:56 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff9785c410>, 'Co
19:06:31 failed to fetch https://… INT/SB/SB280 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB280%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
19:06:31 [2027-01-01 19:06:31] ok: heartbeat, 759 bills processed so far
19:06:31 19:06:31 INFO scrapelib: GET - 'https://… INT/SB/SB230 INT.PDF'
19:06:46 19:06:46 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7c50>, 'Co
19:07:06 19:07:06 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f79d0>, 'Co
19:07:33 19:07:33 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7750>, 'Co
19:08:08 19:08:08 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f74d0>, 'Co
19:09:03 19:09:03 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff978f7250>, 'Co
19:10:38 failed to fetch https://… INT/SB/SB230 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
19:10:38 ok: aborted -- archive aborted: 5 consecutive connection failures, last fetching https://… INT/SB/SB230 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB230%20INT.PDF (Caused by Conne
19:10:39 ERROR: ok archive failed, exit 1
19:10:39 {"source": "ok", "run_id": "ok-archive-16e30ee9ba88", "status": "failed", "duration_s": 1237}
== 12-29 stream first 2026-12-29 06:58:50.422000 last 2026-12-29 07:19:35.322000
07:04:47 07:04:47 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB126%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1a350>, 'Co
07:05:42 07:05:42 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB126%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1a5d0>, 'Co
07:07:17 failed to fetch https://… INT/SB/SB126 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB126%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
07:07:17 [2026-12-29 07:07:17] ok: heartbeat, 1792 bills processed so far
07:07:17 07:07:17 INFO scrapelib: GET - 'https://… INT/hB/HB1022 INT.PDF'
07:07:32 07:07:32 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1aad0>, 'C
07:07:52 07:07:52 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff9a443b10>, 'C
07:08:17 07:08:17 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1a850>, 'C
07:08:52 07:08:52 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1a5d0>, 'C
07:09:47 07:09:47 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1a350>, 'C
07:11:22 failed to fetch https://… INT/hB/HB1022 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1022%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0x
07:11:22 [2026-12-29 07:11:22] ok: heartbeat, 1793 bills processed so far
07:11:22 07:11:22 INFO scrapelib: GET - 'https://… INT/SB/SB124 INT.PDF'
07:11:37 07:11:37 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a19e50>, 'Co
07:11:57 07:11:57 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a19bd0>, 'Co
07:12:23 07:12:23 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a19950>, 'Co
07:12:58 07:12:58 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a196d0>, 'Co
07:13:53 07:13:53 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a19450>, 'Co
07:15:29 failed to fetch https://… INT/SB/SB124 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/SB/SB124%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xff
07:15:29 [2026-12-29 07:15:29] ok: heartbeat, 1794 bills processed so far
07:15:29 07:15:29 INFO scrapelib: GET - 'https://… INT/hB/HB1025 INT.PDF'
07:15:44 07:15:44 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a191d0>, 'C
07:16:04 07:16:04 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a18b90>, 'C
07:16:29 07:16:29 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a18cd0>, 'C
07:17:04 07:17:04 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a182d0>, 'C
07:17:59 07:17:59 WARNING scrapelib: got HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0xffff93a1ad50>, 'C
07:19:34 failed to fetch https://… INT/hB/HB1025 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by ConnectTimeoutError(<urllib3.connection.HTTPSConnection object at 0x
07:19:34 ok: aborted -- archive aborted: 5 consecutive connection failures, last fetching https://… INT/hB/HB1025 INT.PDF: HTTPSConnectionPool(host=…, port=443): Max retries exceeded with url: /cf_pdf/2027-28%20INT/hB/HB1025%20INT.PDF (Caused by Con
07:19:35 ERROR: ok archive failed, exit 1
07:19:35 {"source": "ok", "run_id": "ok-archive-4b5a8650338b", "status": "failed", "duration_s": 1246}
```
