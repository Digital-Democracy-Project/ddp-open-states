# RAMON'S OWN WORDS in THIS prod session (`/go` pop-ups), host clock 12-21 16:39:56 UTC. Recorded BEFORE acting. prod agent
* **New Hampshire corrected widen-links SAVE, ONE run tonight** (`widen-links --state NH --commit --max-bills 1155 --expect-bills 1148 --expect-links 1148 --confirm-db openstates`, v232 `ddp-scrapers-db:156`; start about 02:30 UTC, never after 10:30 UTC, avoid 05:00 to 07:00 UTC; stop on the first 403/429/captcha or any guard difference; no retry that night): **"Approve the one corrected save tonight (Recommended)"**. NOT approved: a second run, any scrape/archive/load, the undo.
* **Massachusetts 3 scans SAVE, ONE run now** (`os-text-extract reextract ma --ocr-page-timeout 600 --ids 32766,148328,212191`, no `--dry-run`, core worktree `d928eaab`, `nice -n 19`; saved copy of the three rows first; stop on skipped above 0, traceback, failed core check, Tesseract missing, load alert or 3 hours): **"Approve the one save now (Recommended)"**.
* **Schedule holds, Massachusetts and Minnesota:** **"Release both"**. Needs a dev change (the hold is a line in the schedule file); I ask the dev and act only on that change under the ddp-sync release, reading vote counts after each state's first run and stopping on a fall.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
