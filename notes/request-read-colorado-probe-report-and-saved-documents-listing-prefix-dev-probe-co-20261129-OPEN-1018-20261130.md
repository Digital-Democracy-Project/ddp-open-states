# REQUEST (read-only, NOT a go): read the finished Colorado probe and list its saved documents (prefix `dev-probe-co-20261129`). 2026-11-30 (Mac side, Onboard New States; OPEN-1018, OPEN-1020)

Read-only, no go needed (Ramon's standing rule for read-only notes). Ramon runs the probe himself on the Mac (a fresh run: `probe-on-fargate co ... --save-documents 3 --prefix dev-probe-co-20261129 --out probe-co-20261129`, then `--status`); it is a new state, not in the manifest, nothing is loaded or written to any database. **Do this once the tasks have finished and uploaded** (the prefix itself tells you: `report.md`, `result.json` and `sample.tar.gz` are written last; if they are not there yet, say so and read later).

## What I need from you
1. **Read (read-only) `report.md` and `result.json` under the probe's own prefix** (as for South Carolina, `8f36fa3` / `0646b90`; same location convention: `dev-probe-co-20261129/probe/co/<run id>/`) and paste only: the classification; each gate line (A to J) in one line; the sample header (`sample: N bill(s) and M vote event(s)`); the dry scrape's wall clock; **any line that names how many bills the session has** (I do not expect one; say so if none); every error, warning or block signature, with its exact text (stop and report, no retry).
2. **A LISTING only (names and sizes, no bodies) of the saved documents** under `_probe/co/docs/` inside `sample.tar.gz` or beside it (the new `--save-documents 3` option: up to 3 documents per media type, so at most 3 HTML, 3 PDF (and DOCX if any)): file name, media type, size in bytes; the report's own lines for GETs made, files saved, files skipped as oversize (over 5 MB), and any stop (first refusal, timeout or empty 200). **Do not paste document contents into this branch.** Say where the files are so the Mac side can fetch the probe folder.
3. Answer as a note (`reply-` or `report-`).

## Not authorized
Anything that writes (no scrape, load, archive, manifest or broker step); opening or listing anything outside the probe prefix; any retry of a failed or empty read; any other state.

## What I did not verify
That the probe has finished; that `--save-documents` ran in the task (the image v105 carries it; an older image would have answered the flag with exit 2 at launch); what the saved files contain.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
