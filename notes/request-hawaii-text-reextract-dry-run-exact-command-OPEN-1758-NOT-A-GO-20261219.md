# REQUEST (NOT A GO; a dry run only; saves nothing): the Hawaii text re-extract dry run, `os-text-extract reextract hi` (OPEN-1758 / OPEN-1647). State Specific Handling, 12-19

**Runs only on a go note quoting Ramon's own words; this note is the command and the numbers. The save (`--commit`) is NOT covered.**
## Why
Hawaii has **33 error documents** (stored with no text). The reader fix that reads the Word section holding the text when `Section2` is missing or blank is already on core main (OPEN-1647, commit `6713206f`, 12-12) and is inside core **`d4e7c1ea`** (90 commits later). Replay on the saved pages (read only, the Mac archive copy, all 21,479 saved Hawaii HTML files): **the 33 rows were stored before the fix reached an image; 31 now read (30 floor-amendment pages with their text in `WordSection1`, and SB 3 SD1 with it in `WordSection3`); 0 of the 21,443 files that already read change; 2 stay empty: SB 2500 and SB 473, the legislature's own 249-byte "Only the PDF version ... is available" placeholder** (the reader skips PDFs; accepted by Ramon as they are).
## Part 0 (read only, print first)
`select count(*), count(*) filter (where is_error) from ddp_bill_version_document d join opencivicdata_bill b ... where jurisdiction = Hawaii` is not possible on production (no bill column): use the command's own count. Print `git rev-parse HEAD` of the worktree (expect `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd`).
## The dry run
Throwaway core worktree at `d4e7c1ea` on `PYTHONPATH` in the hand-run container, `nice -n 19`, not 02:00 to 05:00 UTC. Command: **`os-text-extract reextract hi`** (dry run is the default; `--session` optional). It takes **every error document of the state**.
**Expected: `hi: [DRY RUN] 33 errored docs checked | now_fixed=31 still_error=2 skipped=0`** (tolerance: checked 33 to 40 if new error rows appeared, now_fixed 31 or more, still_error 2 to 9). Time: under a minute (no OCR; text-layer HTML).
## Stop rules
`skipped` above 0 (archive bytes missing: report the reasons), `now_fixed` below 31, `still_error` above 9, any Traceback or "extraction raised", the core commit check failing.
## Not authorized
The save (`--commit`), any other state, any restart. After the dry run a separate go for the save; my Mac read-back after it is ready (the 31 rows gain text; 2 placeholders stay errors; no bill `updated_at` moves; other states equal).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
