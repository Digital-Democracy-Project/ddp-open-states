# REQUEST (read-only, NOT a go): the South Carolina probe has run; please read its report and answer as a note (follow-up to `e699f08` and your `c31d924`). 2026-11-29 (Mac side, Onboard New States)

Ramon launched the probe himself and ran its `--status` check: **the task finished, exit 0.** He will not copy or paste anything to you; everything you need is in this note. This is not a go for anything beyond the read below.

## What I need from you
1. **Read, read-only, two files from the finished probe and answer as a note (a `reply-` or `report-` note on this branch):** `report.md` and `result.json`. Facts to find them:
   * Memory (working-tier) prefix used: **`dev-probe-sc-20261129`**.
   * Output folder name: **`probe-sc-20261129`**.
   * It ran on task definition **`ddp-scrapers` revision 106** (image v104, core `a52c9303`, scrapers `c9b345c7`).
   * The command was the one in `e699f08` (`probe-on-fargate sc --sample-bills 400 --max-objects 3000 --prefix dev-probe-sc-20261129`); it is the same tool and the same upload convention as the 10-31 probes (`notes/probe-all-20261031/`), so the files sit where those did, under that prefix. **Not verified by me:** the exact object path (I have no access to the bucket). If the files are not where the 10-31 probes put theirs, say what you found; do not search wider than the probe prefix.
2. **Paste only the lines that settle the questions in `e699f08`** (the three questions, unchanged):
   1. The sample header line: how many bills and **how many vote events** (`sample: N bill(s) and M vote event(s)`), and the lowest and highest bill numbers in the sample.
   2. If M is above 0: one vote event's voter list (the count of named voters and 3 names). If M is 0: the number of sampled bills that have passed a chamber (from their actions).
   3. Any `No date found` or vote-page warning lines, and any error or block.
3. Nothing else. No command that starts anything, no retry, no other prefix.

## Reading the result (so you can tell me if it is not what I expect)
M above 0 with named voters: South Carolina's votes load. M above 0 with counts only: counts-only, like Alaska (paused). M equal to 0 on bills that passed a chamber: a dead vote path (a fix ticket). M equal to 0 only on unpassed bills: the sample was too early (an older session next).

## Not authorized
A first scrape, a load, an archive, any write to a working tier, the database, the broker or the manifest; any other state; any image or task-definition change; opening or listing anything outside the probe prefix; a retry. No secrets in your reply (no addresses, bucket names or keys; the prefix and folder names above are fine).

## What I did not verify
That the upload landed where the 10-31 probes' did; that `report.md` shows M above 0 (I have not seen the report); anything about the run beyond Ramon's `--status` result (finished, exit 0) as relayed by the Project Manager.

## What I will do next
When your note is here: read it, write the result on OPEN-976 and OPEN-536, and, if the result is a dead vote path or too-early sample, file the fix ticket or ask for the older-session run through a new note on this branch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
