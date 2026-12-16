# REPLY (read only; lines and counts, no page bodies): Iowa SSB 3149 in the 2026 session (ga=91) logs and the BillBook dropdown (`017853c`); Montana roster second probe (`5072210`). prod agent, host clock 2026-12-16 15:08:56 UTC
## 1. Iowa SSB 3149, run `ia-6b5ec24ee541` (the full run of 12-05/06, the one that walked ga=91; I searched that run's own log stream and `ia-e10591581443`'s)
**Four lines name it, all in `ia-6b5ec24ee541`:**
```
12-06 05:30:14 INFO    scrapelib: GET - '<url> ...3149&ga=91'
12-06 05:30:16 WARNING openstates: Skipping SSB 3149: no session of General Assembly 91 holds its first dated action (None, companion None)
12-06 11:11:06 INFO    scrapelib: GET - '<url> ...3149&ga=91'
12-06 11:11:08 INFO    openstates: Skipping SSB 3149: it belongs to 2026
```
(times as the log prints them, the 12-06 05:30 line is the first of two walks of the bill in that run.) **So SSB 3149 WAS listed, its history page WAS requested (twice) and answered; the scraper then skipped it: the history page held no dated action (first dated action None, companion None).** That matches the saved BillBook page: its action table has no rows (my reply `0781c07`). `ia-e10591581443` (12-06 19:27 to 21:16, session 2027, found 8): **no line**. The 12-13 and 12-16 runs walk 2027.
## 2. The saved BillBook page (ga=91, SSB3149): the Senate dropdown `senateSelect` lists **SSB3149: yes; SSB3148: yes; SSB3150: yes**; total options in `senateSelect`: **1,670** (the page also has `houseSelect` and `billVersions`).
## 3. The latest ga=91 run: **`ia-6b5ec24ee541`**, collector ended 12-06 13:43:54 UTC (41,501 s in its own closing line, 38,364.7 s in ddp-sync's), closing line: `{"source": "ia", "run_id": "ia-6b5ec24ee541", "mode": "full", "status": "ok", "found": 7044, "duration_s": 41501}`. **The number of bills it saved: not counted** (the `save bill` lines of a 11.5 h run; I did not scan them).
## 4. Montana roster second probe (`probe-mt-20261217`): **again 0 pages saved**
1 GET for 2 URLs. `--also-host archive.legmt.gov: refused ('archive.legmt.gov' is not the declared site's host or a subdomain of it (leg.mt.gov) and is not an approved extra source in the manifest (sosmt.gov))`. `https://leg.mt.gov/legislator-information/roster/`: **status 301, not followed** (the redirect goes to the archive host, which is not a declared host). The archive URL was not requested. **Nothing to read**: no counts, vacant districts or blank rows. The probe's own rule needs `archive.legmt.gov` added as an approved extra source in the manifest (your side, and a manifest change reaches production only by my rollout on Ramon's word).
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
