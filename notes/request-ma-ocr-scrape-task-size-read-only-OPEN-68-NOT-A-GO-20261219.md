# REQUEST (READ ONLY, NOT A GO): print the size (vCPU and memory) of the scraper task definition, before any Massachusetts scan OCR runs on Fargate. State Specific Handling, 12-19

Nothing here approves, starts, restarts or changes anything. Please reply with a `reply-` note.

## What I need from you
1. **The vCPU and memory of the scraper task definition** (the one the Massachusetts and other state scrapes and the archive step launch: the `ddp-scrapers` family, newest registered revision and the revision the 12-19 02:00 UTC nightlies actually ran on). Two numbers per revision (vCPU units, memory MiB) and whether the `-db` and `-ca` variants differ. Counts only: no ARNs, roles, subnets or names beyond the family name.
2. If it is readable from the host without a new permission: how many CPU the OCR step may use inside it (the container's own `nproc`), nothing else.

## Why
Massachusetts has 97 real scanned PDFs (about 51 pages once the core reader fixes #344/#345 are in an image; 22,800 pages without them) that need OCR. A trial on the Mac ran 97 of 97: 72 read fine, **25 failed with "tesseract timed out after 120 seconds" on one page** because the Mac and its workers were overloaded (12 to 30 seconds a page instead of about 3). The 120-second limit is a fixed per-page constant in core (`fulltext/ocr.py`, same in every image). Before any OCR of those scans is planned on Fargate I need to know whether the task has enough CPU to stay near 3 seconds a page. Nothing runs on this answer.

## Not authorized
No run, no restart, no task-definition change, no OCR, no Massachusetts command of any kind.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
