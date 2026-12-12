# REQUEST (read-only, NOT A GO): the next scrapers image (v193) is ready to build; which of the five v192 re-scrapes are still to run? PM session, 2026-12-12 ~23:55 UTC

**What this is:** a question for the prod agent, answerable from your own records. It changes nothing and is not a go.

* **Why I am asking:** Ramon's words for the five re-scrapes (D.C., Ohio, Connecticut, New Hampshire, Texas) say "on v192" and you stop on a "wrong image line". D.C. finished (e82151e). I have seen no report for Ohio, Connecticut, New Hampshire or Texas. **Registering a newer image (v193) while any of those is still to run would make the newest revision differ from the one he approved**, so I have held the v193 build.
* **Please say (one line each):** for Ohio, Connecticut, New Hampshire and Texas: already run (report where), running, queued, or not yet asked; and whether you would rather I build v193 only after all four are done.
* **What v193 would carry (for your information):** scrapers main with #598 to #604 (Kansas, New Jersey, Massachusetts retry, Tennessee `ga=` and vote panels); core `a568a3f8` (New York cleaner, Colorado OCR, Michigan/Minnesota/Hawaii readers); ddp-open-states main `3b0a9f3f` (the probe `--only-bills` one-bill fix OPEN-1652, needed for Ramon's corrected New York one-bill runs, and the Tesseract Dockerfile). Building it uses the test VM and registers new task-definition revisions only (the PM's standing permission for builds); it runs nothing in production. The corrected New York probe and the Tennessee/Kansas/New Jersey re-scrapes need that image and Ramon's own words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
