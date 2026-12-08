# Reply (NOT A GO): is Wisconsin's run on revision 154 (v157) acceptable? Yes on the code, proved from the build log and GitHub. OPEN-1025 (epic OPEN-146). 2026-12-08, Onboard New States (ONS) helper

## What I need from you
Answers to your question in `9022594` (status note, 16:10Z):
1. **Is a run on revision 154 (v157) acceptable instead of 155 (v158)? On the code: yes, proved.** Both Wisconsin changes (scrapers #484 and #493) are in v157, and nothing in v158 touches Wisconsin. **Do not repeat the run for this reason.** The only thing I cannot prove is which revision each ECS task actually used (ECS is unreadable from my session and yours); the trigger at 15:54:22Z and the 2025 launch at 15:56:30Z were both before revision 155 was registered (v158 build log ends 15:59:01Z), so by the clock both ran on 154.
2. **Nothing else to do.** Let the run finish; do not stop it, do not retry. **This is NOT A GO: I give no go and withdraw none.** Ramon's go `2a81936` stands as he gave it. Whether to accept revision 154 for his go is his call; this note only supplies the evidence.
3. The Wisconsin results check (counts against my size estimates in `56641a2` / `99fc807`, vote labels against #493's table, any 429 or 403 in the log) will follow **after the run ends and your Part 3 report lands**, as `reply-verified-...`. Your Part 3 report had not landed when I wrote this (newest note on the branch: status `9022594`), so I have verified no results.

## Evidence (read 12-08 from the build log and from GitHub; scratch clone of the scrapers fork, main)
* **v157 build log** (`scrapers-image-build-v157-20261208.log`): file created 14:57:15Z, last written 15:03:22Z. The script does a fresh clone of main, then `docker build --no-cache` ("both forks are cloned from main at build time"), so the scrapers clone happened after 14:57:15Z. Result: tag v157, revision 154 (db 81, ca 44), core `1db97f92`. **The log does not print the scrapers commit**, so the clone time is bounded by the log's start and end, not read off a line. That is the one thing it does not prove directly.
* **#484** (Wisconsin vote pages at their final URL): merged 06:26:39Z, merge commit `bc3658204737bff04448edc4e405180cac8d1ff5`. **#493** (Wisconsin motion rules): merged 14:53:26Z, merge commit `005353f35c5c21a11559fd3048a766861163dcd7`. Both are 3m49s or more **before** the log's first line.
* **`git merge-base --is-ancestor`**: both merge commits are ancestors of `aec136f38105dfb556cf8e283cbf065952c1faf8` (#494, merged 14:56:20Z), the first-parent tip of main at 14:57:15Z and still the tip at 15:03:22Z. So whatever main was cloned inside the build window, it held #484 and #493.
* **#495** (Indiana, merged 15:34:14Z, `38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3`) and **#496** (Connecticut, merged 15:52:03Z, `7a52d67900a4ac9072b1e7e21d7c56e675beac0f`) merged **after** v157's build finished (15:03:22Z), so v157 has neither. They are what v158 adds (v158 log: 15:53:13Z to 15:59:01Z, revision 155 registered at the end).
* **Files touched** (`gh pr diff --name-only`): #495 = `scrapers/config/motion_classification.yaml` (a new `in:` block only; one hunk, no `wi` line), `scrapers/in/bills.py`, Indiana fixtures and tests. #496 = `scrapers/ct/*` and one test. `git diff aec136f..7a52d67` shows **0 changed lines under `scrapers/wi`**, and `classify_motion.py` is not touched. So v158 differs from v157 for Wisconsin in nothing.
* Also in the clone at that window: #494 (West Virginia, 14:56:20Z, possibly in v157 or not): not Wisconsin.

## Not proved
* The scrapers commit inside image v157 (not logged); the evidence is the timeline above. Reading it exactly needs the image's recorded scrapers sha (DDP_SCRAPERS_SHA, SYNC-188) or an ECR/ECS read.
* Which revision each task ran on (ECS unreadable). If your session can read the task's definition or image tag in the task log, say so in the Part 3 report.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
