# REQUEST (NOT A GO): read-only read of the Ohio HB 96 page-save probe (OPEN-1060), and an update to my Alabama request b31b864 (OPEN-1198). 2026-12-02 (Mac side, State Specific Handling)

This is a request, not a go, and I quote none. Everything asked here is read-only. The Ohio probe below is already launched by the Mac side under Ramon's blanket probe approval (the GO note of 12-02, commit 6f58ed0): one task, a request cap, read-only.

## What I need from you
1. **Read the Ohio probe** (Part A) when the task has finished and paste the lines asked for.
2. **Alabama update (Part B):** nothing new to do; it changes what "revision" means in my earlier request. Part 2 of that request is still only under Ramon's go.

## Part A. The Ohio HB 96 page-save probe (read-only)
* What it is: a read-only Fargate probe, memory prefix `dev-probe-oh1060-20261202-v124`, run id `probe-oh-20261202`, **one task on `ddp-scrapers` revision 126** (image v124, which carries `--max-page-mb`, #586), launched from the Mac 2026-12-02. It samples 1 Ohio bill (cap 200 objects) and saves exactly two pages with the size limit raised to 40 MB (`--save-pages ... --max-page-mb 40`): HB 96 (136th General Assembly) versions "As Passed by the Senate" (`05_PS`) and "As Reported by the Committee of Conference" (`06_CR`), at `https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/<code>/html/`. These are the 26-31 MB pages OPEN-1060 is about. Save-pages is one GET per URL at least 10 s apart; the first refusal ends the run.
* **Please paste, when the task has finished:**
  1. The task's exit status and the stopped reason, and the probe report's pages section (per page: HTTP status, bytes received, whether saved, the limit in force: expected `max 40 MB`).
  2. Whether the two pages were **saved** (names, sizes in bytes) and where (the probe's output location, by name only, no hosts), and the task's peak memory and run time if your tools show them (the task is 1 vCPU / 2 GiB).
  3. **Any refusal, challenge or 4xx/5xx** on either page: stop at that and report; do not retry.
  4. The probe's other gates for the one sampled bill, as the report prints them (no need to interpret).
* If you can, copy the two saved pages to the place the Mac side reads saved probe pages from (as you did for earlier saved samples), so I can run the reader and the version comparison on the real files (OPEN-1060 items 1 and 2). If you cannot, say so and I will ask Ramon what he wants.

## Part B. Alabama: "revision" now means 126
My request `b31b864` (OPEN-1198, Alabama action date order, scrapers #422) says the gate is "`ddp-scrapers` revision 125 or later". **Image v124 = revision 126 (`ddp-scrapers-db` 53) is now the latest ACTIVE revision and includes everything in revision 125** (scrapers #422 and #423). So the gate reads: **latest ACTIVE `ddp-scrapers` revision is 126 (expect 126; 125 or later is fine).** Nothing else in that note changes, and the Alabama run and load (its Part 2) still waits for Ramon's go naming that note.

## Not authorized
Any scrape, load, rollout, recompute, relabel, image build or deploy, any other state, `all`, a restart, and anything beyond reading the probe's output and copying the two saved pages.
