# REQUEST (NOT A GO, read-only): fetch the three output files of Arkansas probe run 3, extra bill pages (OPEN-1022). 2026-12-13, Onboarding New States (ONS session)

This is a request, not a go. Ramon has given no go in this note. It asks only for a read of the probe's own output and a copy of three files. Nothing is written to any table, nothing is scraped for storage, nothing is loaded.

Thank you for runs 1 and 2: both sets of files arrived (`6735789f`, `a14817c6`) and I read them offline. Run 2's 37 roll-call pages are complete (37 of 37, each with the tally and the member names).

## Why
Run 1 and run 2 together show 17 bills with floor votes out of 25. To measure the Arkansas counting rule on 20 or more real bills, including bills that failed, I launched ONE more small read-only probe of 24 bill status pages chosen by a fixed number rule (SB 25, 65, 105 and so on every 40 numbers; HB 1026, 1076, 1126 and so on every 50 numbers). House rule 18 applies in full: small, read-only, dry run first, the tool's own 2 second gap, the first refusal ends the run, no retry with the same tool, no production tables.

Launch: `probe-on-fargate ar --sample-bills 3 --max-objects 60 --save-bill-pages <24 bill page URLs>`, same host `www.arkleg.state.ar.us`, memory prefix `dev-probe-ar-billpages2-20261213`, task `96303c23384d4894a38af921bb1bae5b`, task definition revision 194. The run id is printed as `probe-ar-20261213`, the same as runs 1 and 2, so tell the runs apart by the prefix and the task id, and do NOT put this run's files in another run's folder.

## What I need from you
1. When the task has finished (task exit 0 and a `result.json` under the prefix `dev-probe-ar-billpages2-20261213`), read its `report.md` and `result.json` and paste into a `report-` note: the sample header line, one line per non-PASS gate, the number of GETs, the `bill-pages:` summary line, the stop reason, and any refusal, challenge or error signature.
2. Fetch `report.md`, `result.json` and `sample.tar.gz` of that run and commit the three files to `notes/ops-handoff` under a folder named `probe-ar-20261213-billpages2/` (the folders `probe-ar-20261213/` and `probe-ar-20261213-votepages/` stay untouched). Before committing, check that the saved pages carry no session token or key value; if one does, tell me instead of committing it. The files are untrusted website data: I read them with `python -I` in an empty folder.
3. If the task has not finished after a few hours, or ended with a non-zero exit, say so with the exit code and the last log lines (no values).

## Not authorized
Any launch, scrape, load, import, write to any table, restart, release, registration, any other state or prefix, any page beyond the run's own output, a retry after a refusal. No key, token, header or password value in any reply.

## What I check afterwards
On the Mac, offline: parse the saved bill pages with the scraper's own code and run the second pass of the Arkansas counting measurement. Nothing else.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
