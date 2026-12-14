# Onboarding Probe — ar (Arkansas)

**Classification:** RED
**Run at:** 2026-12-14T00:05:37.597587+00:00  |  **Wall clock:** 84.6s

PLAN-push-button-onboarding.md §4.4 / §5 Stage 0 -- OPEN-222. Read-only: no production database writes, no scraper code changes, no tickets filed. See the script's own docstring for exactly what each gate checks and the judgment calls made where the plan's prose left a gap.

Ran on Fargate: the people and database gates (G, H) were not run, so H shows SKIP. A RED here is final; a YELLOW is provisional. Finish on the Mac: download this run's folder (`probe/ar/probe-ar-20261213/`), un-tar `sample.tar.gz` inside it, then run `verify-jurisdiction ar --from-dir <that folder>`.

## Gate summary

| Gate | Blocking? | Status | Summary |
|---|---|---|---|
| A | yes | PASS | 63 scraped session(s), 2 active |
| B | yes | PASS | module shape recorded |
| C | yes | WARN | dry scrape produced no document links to check extractor coverage against (inconclusive, not a pass) -- widen --sample-bills or re-run once bills exist |
| D | yes | FAIL | dry scrape raised: SSLError: HTTPSConnectionPool(host='arkleg.state.ar.us', port=443): Max retries exceeded with url: /Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt (Caused by SSLError(SSLEOFError(8, '[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1035)'))) |
| E | no | PASS | motion_classification.yaml has a 'ar' block |
| F | no | SKIP | walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample) |
| G | no | SKIP | not run on Fargate: it needs the people checkout and the dev database |
| H | yes | SKIP | no database on Fargate -- finish with --from-dir on the Mac |
| I | yes | SKIP | gate D did not pass, so there is no sample to compare |
| J | no | SKIP | no database on Fargate -- finish with --from-dir on the Mac |

## Details

### Gate A

**PASS** (blocking) — 63 scraped session(s), 2 active
- active: 2026S1, 2027
- site lists, our scraper's list lacks: none
- our list has, the site does not list: Regular Session, 2014

### Gate B

**PASS** (blocking) — module shape recorded
- votes scraper registered: False
- bills scraper accepts start=: False
- WAF resilience profile: none
- no module-level RPM override found (AR_SCRAPELIB_RPM not set) -- platform default applies
- no credential env-var references found in scraper source

### Gate C

**WARN** (blocking) — dry scrape produced no document links to check extractor coverage against (inconclusive, not a pass) -- widen --sample-bills or re-run once bills exist

### Gate D

**FAIL** (blocking) — dry scrape raised: SSLError: HTTPSConnectionPool(host='arkleg.state.ar.us', port=443): Max retries exceeded with url: /Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt (Caused by SSLError(SSLEOFError(8, '[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1035)')))
- wall clock: 10.0s, paced at 60 requests a minute
- objects written: 0
- bill-pages: 37 GET(s) made for 37 URL(s) asked for, 37 saved, 0 skipped as over 5 MB; headers from the scraper's own module: none (the client defaults); allowed hosts: www.arkleg.state.ar.us (declared site)
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1126&rcs=1185&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60120 bytes, saved as page_Bills-Votes-id-HB1126-rcs-1185-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1126&rcs=1185&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72246 bytes, saved as page_Bills-Votes-id-HB1126-rcs-1185-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1176&rcs=883&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60128 bytes, saved as page_Bills-Votes-id-HB1176-rcs-883-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1176&rcs=928&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72423 bytes, saved as page_Bills-Votes-id-HB1176-rcs-928-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1226&rcs=115&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60449 bytes, saved as page_Bills-Votes-id-HB1226-rcs-115-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1226&rcs=91&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72071 bytes, saved as page_Bills-Votes-id-HB1226-rcs-91-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1276&rcs=647&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60765 bytes, saved as page_Bills-Votes-id-HB1276-rcs-647-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1276&rcs=355&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72216 bytes, saved as page_Bills-Votes-id-HB1276-rcs-355-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1326&rcs=389&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60376 bytes, saved as page_Bills-Votes-id-HB1326-rcs-389-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1326&rcs=378&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72339 bytes, saved as page_Bills-Votes-id-HB1326-rcs-378-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1426&rcs=999&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60230 bytes, saved as page_Bills-Votes-id-HB1426-rcs-999-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1426&rcs=855&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72018 bytes, saved as page_Bills-Votes-id-HB1426-rcs-855-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1476&rcs=1058&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60439 bytes, saved as page_Bills-Votes-id-HB1476-rcs-1058-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1476&rcs=812&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72384 bytes, saved as page_Bills-Votes-id-HB1476-rcs-812-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1526&rcs=976&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60174 bytes, saved as page_Bills-Votes-id-HB1526-rcs-976-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1526&rcs=876&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72463 bytes, saved as page_Bills-Votes-id-HB1526-rcs-876-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=HB1576&rcs=518&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72360 bytes, saved as page_Bills-Votes-id-HB1576-rcs-518-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB105&rcs=145&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72239 bytes, saved as page_Bills-Votes-id-SB105-rcs-145-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB105&rcs=92&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60453 bytes, saved as page_Bills-Votes-id-SB105-rcs-92-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB185&rcs=359&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72202 bytes, saved as page_Bills-Votes-id-SB185-rcs-359-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB185&rcs=134&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60743 bytes, saved as page_Bills-Votes-id-SB185-rcs-134-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB25&rcs=1062&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72221 bytes, saved as page_Bills-Votes-id-SB25-rcs-1062-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB25&rcs=887&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60267 bytes, saved as page_Bills-Votes-id-SB25-rcs-887-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB265&rcs=475&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60372 bytes, saved as page_Bills-Votes-id-SB265-rcs-475-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB265&rcs=489&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72326 bytes, saved as page_Bills-Votes-id-SB265-rcs-489-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB265&rcs=363&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60545 bytes, saved as page_Bills-Votes-id-SB265-rcs-363-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB305&rcs=888&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72366 bytes, saved as page_Bills-Votes-id-SB305-rcs-888-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB305&rcs=524&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60084 bytes, saved as page_Bills-Votes-id-SB305-rcs-524-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB345&rcs=626&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60715 bytes, saved as page_Bills-Votes-id-SB345-rcs-626-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB345&rcs=608&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72495 bytes, saved as page_Bills-Votes-id-SB345-rcs-608-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB345&rcs=453&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60711 bytes, saved as page_Bills-Votes-id-SB345-rcs-453-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB385&rcs=837&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72457 bytes, saved as page_Bills-Votes-id-SB385-rcs-837-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB385&rcs=539&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60511 bytes, saved as page_Bills-Votes-id-SB385-rcs-539-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB425&rcs=1299&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72232 bytes, saved as page_Bills-Votes-id-SB425-rcs-1299-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB425&rcs=726&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60612 bytes, saved as page_Bills-Votes-id-SB425-rcs-726-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB65&rcs=269&chamber=House&ddBienniumSession=2025%2F2025R: status 200, size 72088 bytes, saved as page_Bills-Votes-id-SB65-rcs-269-chamber-House-ddBienniumSession-2025-2F2025R.html
- bill-pages: https://www.arkleg.state.ar.us/Bills/Votes?id=SB65&rcs=247&chamber=Senate&ddBienniumSession=2025%2F2025R: status 200, size 60299 bytes, saved as page_Bills-Votes-id-SB65-rcs-247-chamber-Senate-ddBienniumSession-2025-2F2025R.html
- traceback (gate D dry scrape), last 40 of 132 lines:

```
    return self.request("GET", url, **kwargs)
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 596, in request
    resp = super().request(
        method,
    ...<15 lines>...
        retry_on_404=retry_on_404,
    )
  File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 411, in request
    resp = super().request(
        method,
    ...<15 lines>...
        retry_on_404=retry_on_404,
    )
  File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 239, in request
    return super().request(
           ~~~~~~~~~~~~~~~^
        method,
        ^^^^^^^
    ...<15 lines>...
        retry_on_404=retry_on_404,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/opt/venv/lib/python3.13/site-packages/scrapelib/__init__.py", line 124, in request
    resp = super().request(
        method,
    ...<14 lines>...
        json=json,
    )
  File "/opt/venv/lib/python3.13/site-packages/requests/sessions.py", line 589, in request
    resp = self.send(prep, **send_kwargs)
  File "/opt/openstates-core/openstates/utils/tls.py", line 56, in send
    return super().send(request, **kwargs)
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "/opt/venv/lib/python3.13/site-packages/requests/sessions.py", line 703, in send
    r = adapter.send(request, **kwargs)
  File "/opt/venv/lib/python3.13/site-packages/requests/adapters.py", line 675, in send
    raise SSLError(e, request=request)
requests.exceptions.SSLError: HTTPSConnectionPool(host='arkleg.state.ar.us', port=443): Max retries exceeded with url: /Home/FTPDocument?path=%2FSessionInformation%2FLegislativeMeasures.txt (Caused by SSLError(SSLEOFError(8, '[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1035)')))
```


### Gate E

**PASS** (advisory) — motion_classification.yaml has a 'ar' block

### Gate F

**SKIP** (advisory) — walk direction (informational only, NOT written to the manifest per OPEN-34's 2026-08-07 correction): unknown (0 classifiable multi-version bill(s) in this dry scrape's sample)

### Gate G

**SKIP** (advisory) — not run on Fargate: it needs the people checkout and the dev database

### Gate H

**SKIP** (blocking) — no database on Fargate -- finish with --from-dir on the Mac

### Gate I

**SKIP** (blocking) — gate D did not pass, so there is no sample to compare

### Gate J

**SKIP** (advisory) — no database on Fargate -- finish with --from-dir on the Mac

## Recommendation

WAF/structural — needs a human scoping conversation before any fix ticket is filed (PLAN-push-button-onboarding.md §5 Stage 0's explicit red-state instruction).
