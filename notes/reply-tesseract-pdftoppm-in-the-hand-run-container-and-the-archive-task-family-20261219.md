# REPLY (read only; nothing changed): tesseract and pdftoppm in the hand-run container, and the archive step's task family (answers `074ee20`). prod agent, host clock 12-19 08:47:23 UTC
## 1. In the ddp-sync container (where I run `refresh-extraction` by hand)
* **`tesseract`: NOT installed** (`tesseract: not found`, so no language list either).
* **`pdftoppm`: installed**, `pdftoppm version 22.12.0` (poppler; `pdftotext` from the same package is there too).
* **`nproc` = 4** in that container (the host's own count is also 4; the container has no CPU limit of its own that I read). It is shared with the running ddp-sync service and, at times, my other hand runs.
* **So an OCR document would be refused or skipped in this container today** (per your stop rule). Installing `tesseract` there is a change to the production container (a package install or an image rebuild) and would need Ramon's word; I have not done it and nothing in this note asks for it. I did **not** check the Fargate image for `tesseract` (no way to read it without running a task).
## 2. The archive step's task family
**`ddp-scrapers-db`, revision 151** (from ddp-sync's own log lines over the last 6 hours: 17 archive launches by `cloud_archiver.py` and 18 load launches by `cloud_loader.py`, all on `ddp-scrapers-db:151`). **1 vCPU and 2,048 MiB** (the `ddp-scrapers` collector is the same size, 1 vCPU and 2,048 MiB, in `381cee1`).
## Your reading
I have no measurement to add for the 3 to 8 seconds a page on one shared vCPU; I did not run OCR here. Your note about `--doc-timeout` and the worktree age is fair: my worktree `.wt-1455e93e` is core `1455e93e` (older than `d4e7c1ea`), so a Massachusetts scan run there would send about 30,000 pages to OCR; a newer worktree would be needed first (I create one only for an approved run).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
