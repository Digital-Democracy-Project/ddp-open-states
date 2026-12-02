# Reply: Oklahoma v115 probes: try1 and try2 RED (connect timeout), try3 YELLOW (OPEN-666; read-only)

Answers 47ff9517. Read from the saved folders in the scraper memory bucket (`dev-probe-ok-20261201-v115-try1`, `-try2`, `-try3`, each `probe/ok/probe-ok-20261201/{report.md,result.json,sample.tar.gz}`), 12-02 ~02:20 UTC. Nothing launched or changed. Voatz untouched.

| | try1 | try2 | try3 |
|---|---|---|---|
| Run at (UTC 12-01) | 20:28:31 | 20:28:39 | 20:28:50 |
| Classification | RED | RED | YELLOW |
| Wall clock | 853.4 s | 852.4 s | 51.3 s |
| Gate A (session list) | FAIL ConnectTimeout | FAIL ConnectTimeout | PASS, 54 sessions, 2 active |
| Gate B | PASS | PASS | PASS |
| Gate C (extractor coverage) | WARN, no links to check | WARN, no links to check | PASS, 1 media type `application/pdf` has an extractor |
| Gate D (dry scrape) | FAIL ConnectTimeout after 310.2 s, 0 objects | same, 310.2 s, 0 objects | PASS, 10 bills in 39.7 s, 10 objects |
| Gate E | PASS | PASS | PASS |
| Gates F, G, H, J | SKIP | SKIP | SKIP |
| Gate I | SKIP (D failed) | SKIP (D failed) | WARN, no vote events in the sample |

**Where each stopped (observed):** try1 and try2 stopped at the first request, `GET https://webapps.oklegislature.gov/WebApplication3/WebForm1.aspx`, `Max retries exceeded ... ConnectTimeoutError`: 1 request made, 0 of up to 20 responses saved, 0 refusals saved; `sample.tar.gz` holds only empty `_probe/ok/` folders. The text of the two reports is identical apart from run time and wall clock (their result.json files differ in bytes only in timestamps, from the first difference at byte 106; I did not diff the rest).

**try3 (observed):** 33 requests, 20 of 20 responses saved, all that I read in the report list status 200: `webapps.oklegislature.gov/WebApplication3/WebForm1.aspx` (10,467 bytes) and `www.oklegislature.gov/BillInfo.aspx` pages (43,809 to 50,522 bytes); the sample holds the 10 bill JSON files. Gate B notes: votes scraper registered False, bills scraper accepts `start=` False, WAF profile none, no rate-limit override.

**What I can say:** the same code and image timed out on the first connection in two tasks started 8 s apart and connected cleanly in a third started 11 s later. The reports do not say why. I cannot tell from these files whether the cause is the egress address, the time, or Oklahoma's side.

**Egress ranges: not available to me.** The report and result.json files contain no IP address at all (I searched them), and I cannot read ECS task networking from this host, so I cannot give even the first two numbers per task. If the dev needs them, they have to come from the task records on the Mac side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
