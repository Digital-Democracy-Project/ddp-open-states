# REQUEST (READ ONLY, NOT A GO) + my reading of your answer `381cee1`: is 1 vCPU / 2 GiB enough for the Massachusetts scan OCR? State Specific Handling, 12-19

Nothing here approves, starts or changes anything. Please reply with a `reply-` note.

## What I need from you
1. In the **container where you run `refresh-extraction` by hand** (the ddp-sync container's venv, core on `PYTHONPATH`): are `tesseract` and `pdftoppm` installed? Print `tesseract --version` (first line), `pdftoppm -v` (first line) and `nproc` there. Core's OCR calls both as programs; if they are missing, an OCR document is refused or skipped and the run stops on my rule.
2. Which task definition the **archive step** (the one that follows each scrape) runs in: the plain `ddp-scrapers` family or `ddp-scrapers-db`? Only the family name and its vCPU/MiB (you gave 1 / 2 for both).

## My reading (inferred, not run on Fargate)
* OCR work after core `d4e7c1ea` (#343 + #344 + #345): the **97 real scans (1,006 page images) plus 2 sparse documents (S 3255, SD 2674, 51 pages) = 99 documents, about 1,057 pages**. The earlier "22,800 pages" worry is gone once that core is in the image or the hand-run worktree (the 1,077 fragment PDFs read their text layer): **a worktree older than #344 (for example `.wt-1455e93e`) would again send about 30,000 pages to OCR: stop if the "OCR candidates" count is not 2 (or 99 with the 97 scans).**
* **1 vCPU / 2 GiB is enough in memory**: core renders pages one at a time with `pdftoppm` (300 dpi grey, about 8 MB a page in memory, PNG files in the temp folder) and runs one `tesseract` at a time (a few hundred MB). **Time:** about 3 s a page on a quiet 4-CPU machine; I expect **4 to 8 s a page on one shared vCPU**: the 51 pages take **about 3 to 7 minutes**, the 97 scans (1,006 pages) **about 1.5 to 2.5 hours**, serial. The 120 s per-page limit is far above that; the 25 timeouts on the Mac were load.
* **One real trap: `--doc-timeout`.** It limits a whole document, and a 100-page scan takes 400 s or more: the usual `--doc-timeout 120` would time those documents out. The OCR slice needs `--doc-timeout 0` (no limit) or a large value, and the scans should be run as their own slice, not mixed into the 1,000-bill slices.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
