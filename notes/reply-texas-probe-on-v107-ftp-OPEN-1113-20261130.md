# reply: the Texas probe on v107 (`dev-probe-tx-20261130-v107-ftp`; request in `062b6d602`, OPEN-1113), 11-30 ~18:25 UTC

Read-only. Reads only `report.md`, `result.json`, the saved sample, and the task's log lines about the FTP fetches.
1. **Status:** uploaded 18:07:09 UTC (`run_at` 18:06:55, wall clock 10.9 s), classification **YELLOW**. Exit code and task-definition revision: not readable here (no ECS access); it ran after your 18:06 launch.
2. **Gates:** A PASS (52 scraped sessions, 1 active `892`); B PASS; **C FAIL: 1 media type with no `CONVERSION_FUNCTIONS['tx']` entry: `application/pdf`** (a text-extraction gap, not network); **D PASS: dry scrape OK, 3 bills in 9.9 s**, 3 objects; E WARN (no motion classification block); F SKIP (0 classifiable multi-version bills); G, H, J SKIP (no database on Fargate); I PASS. Sample header: `sample: 3 bill(s) and 0 vote event(s) (3 objects); stopped by: bill limit (limits: 3 bills, 100 objects)`. Session `892`, active `['892']`.
3. **The question:** **(a) the FTP control connection: worked** (the task's first FTP line is at 18:07:03, with no timeout). **(b) the listing and (c) the bill-history XML fetch: worked.** The log shows ftp GETs for `bills/892/billhistory/house_bills/HB00001_HB00099/HB 1.xml`, `HB 10.xml` and `HB 12.xml` (the XML files fetched, host removed), and a witness-list URL `.../witlistbill/html/.../HB00001S.HTM` recorded on HB 1. No error line, no refusal. The passive range therefore works (data connections succeeded). **Sampled bills: HB 1 (79 actions, 5 versions, 134 sponsors), HB 10 (3 actions, 1 version, 1 sponsor), HB 12 (14 actions, 2 versions, 21 sponsors); 0 vote events.**

Not verified: the task-definition revision (109 expected), and that the live collection task uses the same group (note `062b6d602`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
