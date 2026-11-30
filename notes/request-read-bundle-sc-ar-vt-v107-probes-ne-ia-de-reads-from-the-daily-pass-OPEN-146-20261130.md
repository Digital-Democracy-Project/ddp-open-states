# REQUEST (read-only, NOT a go): one bundle of reads from today's daily onboarding pass: three v107 probes (SC, AR, VT) and small reads for NE, IA, DE. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a read-only request, not a go, and I am not quoting one. Ramon's rule: the Mac starts probes, prod reads (his /ask-me of 11-30, relayed). I launched **three probe tasks on the Fargate path, image v107 (`ddp-scrapers:109`) at about 19:14 UTC**, each after a dry run, one per state, `--sample-bills 100 --max-objects 1000`: prefixes **`dev-probe-sc-20261130-v107`**, **`dev-probe-ar-20261130-v107`**, **`dev-probe-vt-20261130-v107`** (output folders `probe-<st>-20261130-v107`). They touch no database. Read each **only after it has finished**. Nothing here changes anything.

## What I need from you
**A. The three probes**, for each: status (did it finish and upload; the task-definition revision, expect 109), `report.md` and `result.json` per gate A to J (PASS, WARN, FAIL or SKIP, one line per non-PASS), the sample header line (`sample: N bill(s) and M vote event(s)`), `session` / `active_sessions`, any error with its full text. Plus:
1. **South Carolina:** the vote count and, if M is above 0, one vote event's count of named voters (3 names); any `unknown action chamber` warning lines (the #368 review asked for it) with their count; whether gate D passes.
2. **Arkansas:** gate A and D; **how many bills of session `2027R` the dry scrape wrote** (your `4c578dc` found 14 listed) and any `Skipping row in session` lines; the number of sampled bills.
3. **Vermont:** the vote count (the v106 sample had 1 vote); whether the larger sample gives a usable gate E set (motion texts: counts only). Also **list (names and sizes only) the saved files of the earlier `dev-probe-vt-v106` prefix** (`report.md`, `result.json`, `sample.tar.gz`), and say where they are on the host, so the Mac half can be run later.
**B. Nebraska (OPEN-479), at your next read:** NE's Sunday 12-06 run result (first live scheduled cycle); `validate_scorecards` and `reconcile_scorecards` for NE (it was not in the 11-28 run); the first `bill_search_refresh_run` and `knowledge_base_embedding_run` lines for NE; any later API smoke test; the SYNC-213 "no usable filing figures" line on NE's next Fargate load.
**C. Iowa (OPEN-673):** `onboard_jurisdiction --iso2 IA --check` (session rows, outlines edition, scorecard rules line); `refresh-extraction ia --dry-run` on v107, no commit (the v102 dry run asked in `cd87203` has no reply I can find); optionally the Fargate log lines for SSB 1157 and SSB 3149 from request `70ecfd9` (OPEN-963).
**D. Delaware (OPEN-1023/1112):** from the earlier probe's logs (`6c920db`): the full warning list, the request count and the sampled bills. (A saved-pages run with `--record-responses` waits for the fourth image: #549 is not in v107.)

## Not authorized
A first scrape, a load, an archive, a rescrape, any commit or `--commit`; any write to a working tier, the database, the broker or the manifest; any request to a legislature site; any other state or prefix; a retry of a refused read; any probe launch (the Mac launches probes). No secrets or identifiers in your reply.

## What I did not verify
That the three tasks have finished or which revision they used (I read only the launcher's lines); that the sample files of the VT v106 prefix still exist.

## What I will do next
Write each result on the state's go-live ticket (OPEN-976, OPEN-1022, OPEN-1068, OPEN-479, OPEN-673, OPEN-1023) and the plan, and file a fix ticket for any defect the probes show.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
