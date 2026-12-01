# REQUEST (read-only, NOT a go): read the California v112 probe (addendum to `a638a18` and `4216375`). 2026-12-01 (Mac side, Onboard New States; OPEN-1066, OPEN-1131, OPEN-1162)

Not a go, and I am not quoting one. The probe ran on `ddp-scrapers-ca:4` (image ca-v112, California's own task-definition family), launched from the Mac after a dry run, on Ramon's own word relayed by the Project Manager ("California, one small run"; he then added `ddp-scrapers-ca` to the scraper user's run-task permission himself). **Read it after it has finished.**

## What I need from you
1. **California, prefix `dev-probe-ca-20261201-v112`** (10 bills, 200 objects, `--record-responses 20`; the task starts its own database from the downloaded dump, so it takes minutes, the trial took 589 s): the task's log lines that start with `TRIAL ` (database start seconds, the downloads server's answer, download and load seconds, disk used and free, peak memory, scrape seconds and exit code, total seconds); `report.md` and `result.json`: gates A to J with a one-line reason for each non-PASS, the sample header line, warnings, any error; the vote events (counts, named voters, chambers) and **every distinct `motion_text` with chamber, count, stored classification and pass count** (the sample `sample.tar.gz`; names and counts only: OPEN-1162 needs it to measure the committee "Do Pass" rule); and the task-definition revision it ran on (expect 4).
2. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
Anything beyond launch acceptance (launched about 07:0x UTC); whether the family's size (disk, memory) holds a 10-bill sample as the trial's did for 50 bills.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
