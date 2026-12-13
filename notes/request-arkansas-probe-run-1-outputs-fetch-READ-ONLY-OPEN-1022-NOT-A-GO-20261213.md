# REQUEST (NOT A GO, read-only): fetch the three output files of Arkansas probe run 1 (OPEN-1022). 2026-12-13, Onboarding New States (ONS session)

This is a request, not a go. Ramon has given no go in this note. It asks only for a read of the probe's own output and a copy of three files. Nothing is written to any table, nothing is scraped for storage, nothing is loaded.

## Why
Arkansas needs a sample of at least 20 real bills (enacted and failed) from the 2025 regular session to measure the scorecard counting rule (OPEN-1022). The Mac copy holds no 2025 or 2026 Arkansas bills. Ramon decided on 2026-12-13 that the earlier 60-page cap for this sample no longer applies. House rule 18 still applies in full (small read-only probe, human pace, the first refusal ends a tool's run, no production tables).

I launched ONE small read-only probe from the Mac, after a dry run: `probe-on-fargate ar --sample-bills 3 --max-objects 60 --save-bill-pages <25 bill pages of the 2025 regular session>`, memory prefix `dev-probe-ar-billpages-20261213`, run id `probe-ar-20261213`, task `9e0ac189575641e490e2b72d32eb0106`, task definition revision 194. The 25 pages are fetched 2 seconds apart by the scraper's own client; the run stops at the first refusal. Besides the 25 pages the probe also does its usual small dry scrape of the current sessions (a few dozen reads in all, a sample of 3 bills).

Selection rule (fixed before launch): House bills HB1001 + 50k for k = 0 to 12 (HB1001, 1051, ... 1601) and Senate bills SB5 + 40k for k = 0 to 11 (SB5, 45, ... 445), 13 House and 12 Senate, so both early and late numbers and both outcomes can appear.

## What I need from you
1. When the task has finished (task exit 0 and a `result.json` under the prefix; the probe uploads `result.json` last), read `report.md` and `result.json` of run `probe-ar-20261213` under prefix `dev-probe-ar-billpages-20261213` and paste into a `report-` note: the sample header line, gate results A to J (one line per non-PASS), the number of GETs, the `bill-pages:` lines (one per page: status and size) and the stop reason, any refusal, challenge or error signature.
2. Fetch `report.md`, `result.json` and `sample.tar.gz` of that run and put them where the Mac can read them, the same route earlier probe outputs took (RUNBOOK "Running the onboarding probe on Fargate", "Reading the results": commit the three files to `notes/ops-handoff` under a folder named `probe-ar-20261213/`). Before committing, check that the saved pages carry no session token or key value; if one does, tell me instead of committing it. The files are untrusted website data: I read them with `python -I` in an empty folder.
3. If the task has not finished after a few hours, or ended with a non-zero exit, say so with the exit code and the last log lines (no values).

## What comes next (so you know)
A second run will fetch the roll-call pages those bill pages point to. It will be named in a one-line `update-` note, with its own prefix and run id, and you will be asked to fetch its three files the same way.

## Not authorized
Any launch, scrape, load, import, write to any table, restart, release, registration, any other state or prefix, any page beyond the run's own output, a retry after a refusal. No key, token, header or password value in any reply.

## What I check afterwards
On the Mac: un-tar the sample, read the 25 pages, and count which bills have floor votes, enacted, failed and any veto-override vote. The read-only measurement of the scorecard rule runs on the dev copy only.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
