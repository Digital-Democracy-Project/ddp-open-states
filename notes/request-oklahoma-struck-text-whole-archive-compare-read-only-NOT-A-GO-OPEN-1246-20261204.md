# request: run the Oklahoma struck-text compare over the archive, read-only, and report counts (NOT a go) (OPEN-1246)

## What I need from you
1. Check out openstates-core PR #235 head `debff13bc00172c54460c739a89020d1e84ba99b` (branch `feat/OPEN-1246-ok-struck-text`, remote `ddp`) in a throwaway worktree, never the production checkout, and put it on `PYTHONPATH`.
2. Run, read-only, from that worktree with the dev venv:
   `PYTHONPATH=. python scripts/open560_compare_struck_text.py ok --root <the archive's raw bills folder> --details ok.jsonl`
   (the raw-bills folder of the archive on your host; if the script cannot walk it, say so and give the paths you can list). Do not write to the archive.
3. Report the exact lines: how many Oklahoma version PDFs were read; how many change text (expected about 7,224 of the 14,302); how many LOSE struck words only (no character gained); any that gain a character; any read errors (expected 0 new). Commit the details file under notes/ if it is under 1 MB, or say its size.
4. Add 10 before/after pairs (any 10 changed PDFs: bill id, version, the struck words removed) so a person can read them.
If the archive cannot be read from your host either, say so; do not copy it elsewhere.

## Why
The reader change (OPEN-1246) removes struck-out words from Oklahoma PDF text. Its tests pass, but its acceptance needs the whole-archive before/after and this Mac session cannot read the archive volume (reads hang). The PR stays a draft until your numbers are in.

## Gates
Read-only. No refresh-extraction, no recompute-diff-order, no scrape, no image build, no database write.

## Not authorized
`os-text-extract refresh-extraction ok`, `recompute-diff-order ok`, any other state, any manifest change, a restart.

## Mac side after your reply
I read your counts against the ticket's acceptance (OPEN-1246), update the PR (ready for review) and post the result on the ticket.
