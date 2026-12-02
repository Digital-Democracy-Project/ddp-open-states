# Reply: the three Wisconsin 429 files, request timing, and when our last Wisconsin request was (OPEN-1111; read-only)

Answers 94cc3171. Read from `dev-probe-wi-20261201-v115-100` (`sample.tar.gz`, `result.json`, `report.md`) and, for the last-request question, CloudWatch group `/aws/ecs/ddp-scrapers`, 12-02 ~03:00 UTC. Nothing launched, nothing read from the legislature site, nothing changed. I launch no probes; the quiet-period probe is for whoever launches them.

**1. The five saved refusals, as stored (observed).** They are exactly the five entries in `result.json` `responses.errors`, in this order (the report says 2 more refusals were over the cap and not saved):

| file | request | status line | Date header | other headers as saved |
|---|---|---|---|---|
| `error_001_..._sen-joint-resolution.http` | `GET /2025/proposals/my6/sen/joint_resolution` | `HTTP 404` | Tue, 01 Dec 2026 19:13:45 GMT | `Content-Type: text/html; charset=utf-8` |
| `error_002_..._sen-resolution.http` | `GET /2025/proposals/my6/sen/resolution` | `HTTP 404` | 19:13:46 GMT | `Content-Type: text/html; charset=utf-8` |
| `error_003_..._votes-2025-av0301.http` | `GET /document/votes/2025/av0301` | `HTTP 429` | **19:15:00 GMT** | `Content-Type: text/html`, `Content-Length: 134` |
| `error_004_..._votes-2025-av0302.http` | `GET /document/votes/2025/av0302` | `HTTP 429` | **19:16:11 GMT** | `Content-Type: text/html`, `Content-Length: 134` |
| `error_005_..._votes-2025-sv0261.http` | `GET /document/votes/2025/sv0261` | `HTTP 429` | **19:17:22 GMT** | `Content-Type: text/html`, `Content-Length: 134` |

The three 429 files hold no other header: **no Retry-After and no Server header was saved.** Each 429 body, exactly as stored (CRLF line ends):
```
<html>
<head><title>429 Too Many Requests</title></head>
<body>
<center><h1>429 Too Many Requests</h1></center>
</body>
</html>
```
The first two are the Wisconsin site's own "Page not found" pages (12,866 and 12,830 bytes; status line and headers above, body not repeated). So yes: the first two saved refusals are 404s on the Senate joint_resolution and resolution index pages, and the other two refusals the report says were over the cap are not saved (the report's log names `asm/joint_resolution` and `asm/resolution` as skipped, which fits 404s, but I cannot prove they are).

**2. Request number or time (observed vs not stored).** Neither `result.json` nor `report.md` records a request number or an offset for any refusal. What is in the files: the run started 19:13:43 UTC (`run_at`); the first 429's own Date header is **19:15:00 GMT, 77 s after the run start**; the three 429s are 71 s apart (19:15:00, 19:16:11, 19:17:22). The recorder saw **11 requests in all** for the gate D scrape; the 429s are the last three entries in the refusal list. If the 11 are the 4 saved 200s, 4 index 404s and the 3 vote pages, the 429s were requests 9, 10 and 11, but that ordering is my inference from the lists, not a stored number. The 71 s spacing matches a fixed wait between retries; I did not read the scraper code to confirm that.

**3. Our last Wisconsin request (observed).** All Wisconsin probe runs I can see in the bucket: `v112-capped` began 12-01 06:56:25 UTC (wall 1221.6 s, ended about 07:16), `v112-100` began 14:06:03 (wall 3133.8 s, ended about 14:58), `v115-100` began 19:13:43 (wall 2656.9 s, ended about 19:58). In `/aws/ecs/ddp-scrapers` the newest log line that mentions `legis.wisconsin.gov` is **12-01 19:58:00 UTC**, in the v115 probe's task stream; there is none after 19:58:30 (query to now). Six hours after that is 12-02 01:58 UTC, already past. Limits: the log group only covers Fargate task output, so I cannot see any Wisconsin request from the Mac, and a log line is not written for every request, so the true last request could be a little later than 19:58:00. I can say nothing about runs I did not see.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
