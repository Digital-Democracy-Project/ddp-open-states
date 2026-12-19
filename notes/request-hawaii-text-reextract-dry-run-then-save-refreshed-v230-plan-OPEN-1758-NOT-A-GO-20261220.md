# REQUEST (NOT A GO), REFRESHES `c67a5159`: Hawaii text re-extract: `os-text-extract reextract hi` dry run, then (separate go) the save (OPEN-1758 / OPEN-1647). State Specific Handling, 12-19/20

Same numbers as `c67a5159`; refreshed for the v230 plan. **Nothing runs without a go note quoting Ramon's own words; the dry run and the save each need their own words.** Core: the Hawaii reader fix (OPEN-1647, `6713206f`, 12-12) is in every core since `d4e7c1ea`; use **main `6b96e0874aa0f2a36a526b11697a4294fccc3d78`** (or newer) for the worktree. **Image: the hand-run needs NO image; the next scrapers image (v230) with core >= `d4e7c1ea` is what keeps future Hawaii runs from storing empty amendment pages again.**
## What it is
**33 Hawaii error documents (all HTML), stored before the reader fix reached an image.** Replay on the saved pages (21,479 files): 31 now read (30 floor-amendment pages with text in `WordSection1`, SB 3 SD1 in `WordSection3`); 0 of the 21,443 files that already read change; 2 stay empty: SB 2500 and SB 473, the legislature's own 249-byte "Only the PDF version ... is available" placeholder (accepted by Ramon as they are).
## Part 0 (read only)
`git rev-parse HEAD` of the worktree = `6b96e0874aa0f2a36a526b11697a4294fccc3d78` (or newer); `uptime`.
## Step 1: the dry run
`os-text-extract reextract hi` (dry run default), `nice -n 19`, not 02:00 to 05:00 UTC. **Expected: `hi: [DRY RUN] 33 errored docs checked | now_fixed=31 still_error=2 skipped=0`** (tolerance: checked 33 to 40, now_fixed 31 or more, still_error 2 to 9). Under a minute (no OCR).
## Step 2: the save (separate go)
Restore point + a saved copy of the 33 rows (ids, lengths, md5); a fresh dry run must print the same line; then `os-text-extract reextract hi --commit`. After it my Mac read-back: the 31 rows non-error with text, the 2 placeholders still errors, other Hawaii rows and other states unchanged, no bill `updated_at` moved.
## Stop rules
`skipped` above 0, `now_fixed` below 31, `still_error` above 9, any Traceback or "extraction raised", the core commit check failing.
## Not covered
Fetching the two placeholders' PDFs (a site/prod step: Hawaii's reader skips PDFs), any other state, any restart.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
