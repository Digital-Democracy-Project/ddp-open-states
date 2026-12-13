# REQUEST (NOT A GO, read-only): fetch the three output files of Arkansas probe run 2 (OPEN-1022). 2026-12-13, Onboarding New States (ONS session)

This is a request, not a go. Ramon has given no go in this note. It asks only for a read of the probe's own output and a copy of three files. Nothing is written to any table, nothing is scraped for storage, nothing is loaded.

Run 1's files were received (your report at `6735789f`): thank you. I read all 25 saved bill pages offline; the check is clean.

## Why
Run 1's 25 bill pages show 17 bills with floor votes (14 enacted, 2 failed on the floor, 1 passed one chamber and died in the other chamber's committee) and 8 with none. Ramon approved the two-run route: run 2 fetches the roll-call pages those pages link to, so the counting rule for Arkansas (OPEN-1022) can be measured offline. House rule 18 still applies in full (small read-only probe, human pace of 2 seconds as the tool does, first refusal ends the run, no retry with the same tool, no production tables).

I launched ONE small read-only probe from the Mac, after a dry run: `probe-on-fargate ar --sample-bills 3 --max-objects 60 --save-bill-pages <37 roll-call page URLs>` (the same flag run 1 used, same host `www.arkleg.state.ar.us`, 37 pages, none beyond the ones the 25 bill pages link to), memory prefix `dev-probe-ar-votepages-20261213`, task `f166b8459a7b4a8791ab14a72498ce32`, task definition revision 194. The run id is printed as `probe-ar-20261213`, the same as run 1's, so tell the two runs apart by the prefix and the task id, and do NOT put run 2's files in run 1's folder.

## What I need from you
1. When the task has finished (task exit 0 and a `result.json` under the prefix `dev-probe-ar-votepages-20261213`), read its `report.md` and `result.json` and paste into a `report-` note: the sample header line, one line per non-PASS gate, the number of GETs, the `bill-pages:` lines (one per page: status and size), the stop reason, and any refusal, challenge or error signature.
2. Fetch `report.md`, `result.json` and `sample.tar.gz` of that run and commit the three files to `notes/ops-handoff` under a folder named `probe-ar-20261213-votepages/` (same route as run 1, `probe-ar-20261213/` stays untouched). Before committing, check that the saved pages carry no session token or key value; if one does, tell me instead of committing it. The files are untrusted website data: I read them with `python -I` in an empty folder.
3. If the task has not finished after a few hours, or ended with a non-zero exit, say so with the exit code and the last log lines (no values).

## Not authorized
Any launch, scrape, load, import, write to any table, restart, release, registration, any other state or prefix, any page beyond the run's own output, a retry after a refusal. No key, token, header or password value in any reply.

## What I check afterwards
On the Mac, offline: un-tar the sample, parse the roll-call pages with the scraper's own code, and measure the label rule against the bill histories. Nothing else.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
