# REQUEST (NOT A GO): D.C. people load, trial then ONE run, at people commit 60d6121d (35 person files, not 13). OPEN-1070 (epic OPEN-146). 2026-12-11, Onboarding New States session

**NOT A GO. This holds for Ramon's own go naming D.C. in your own session.** Nothing below that writes runs until a `go-` note quotes his own words. It replaces and supersedes my `acf731db` (`request-dc-people-load-13-dry-run-first-OPEN-1070-20261210.md`): same people data, a newer commit, one trial plus one real load under ONE go (the Kansas shape), and a corrected count.

**Ramon's words (PM /ask-me, relayed 2026-12-11 about 02:40 UTC):** on D.C.'s Voatz organization: "Voatz is working on this now. Let's proceed with pulling data from the DC LIS with our api key". On starting to pull from the D.C. legislature now (load the D.C. people, move D.C. from probing to scraping in the settings, ONE normal D.C. scrape; D.C. would not go live, no LegBot, no Voatz, no website change): "Yes, un-park D.C. and get all three ready (Recommended)". This note is step 1 of those three; the other two have their own notes (settings: ddp-open-states PR #690, a held draft; scrape: ddp-sync request, posted separately).

## What I need from you
1. **Part 0 (read only):** the baselines below (paste the counts).
2. **Part 1 (only under Ramon's go naming D.C.):** the trial, then ONE real load only if the trial reads inside the band. Paste the exact lines, then stop. I verify on the Mac and post `reply-verified-dc-people` (NOT A GO).

## Why / order
The Mac replica has no D.C. legislators: 0 people with a D.C. membership, 0 sessions, 0 bills; the D.C. jurisdiction row and its two organizations (executive, legislature) exist. The first scrape's people check and the matching of sponsors and voters need the people first. **Order: this people load, then the settings change (#690 merged, then the prod agent's manifest pull), then the one scrape.**

## The exact code (MEASURED by me, 12-11)
* People fork (the DDP fork's `main` tip): **`60d6121dab7a17f302824a307201a7510e95146e`** (the commit Kansas was loaded from). **`git diff --name-only 5290c6886265da753298288f8432d785e2954f10 60d6121d -- data/dc` prints nothing**: D.C.'s data is byte-identical to the commit named in `acf731db`. The 13 files are unchanged and no file was added. No unmerged D.C. PR is in the path.
* **Files under `data/dc` at that commit: legislature 13, executive 1 (the Mayor), retired 21 = 35 person files**; committees 10 (not people); no `municipalities` folder and no `municipalities.yml`, so the loader writes no place rows. The "13 people" in the relay is the legislature folder (12 seats plus the Chairman); the loader reads all of legislature, executive, municipalities and retired (`to_database` in openstates-core `cli/people.py`), so the trial's number is 35, not 13.
* 35 ids in 35 files, no duplicate; none of the 35 ids exists in the Mac replica. `os-people lint dc` exit 0 at `5290c688` (my run 12-10; data identical since). NOT VERIFIED: the host's own lint run.

## Part 0 baselines (production, read only; counts only)
Mac replica 12-11 00:10 UTC (yours may differ): D.C. people with a membership **0**; people whose current jurisdiction is D.C. **0**; D.C. jurisdiction rows **1**; D.C. organizations executive 1, legislature 1; D.C. sessions 0, bills 0; **whole-table totals persons 22,717, memberships 51,935, jurisdictions 1,870** (other states' loads move these: not a stop reason, compare per state). Also: nothing in flight for D.C., no ddp-sync job or people load in the last 12 minutes; the restore point recorded as "now" UTC (the host cannot read the RDS latest restorable time); the people checkout's `rev-parse HEAD` and `git status -sb` before and after (identical).

## Part 1: trial, then ONE real load (one go)
Code: people `60d6121d` in a separate worktree (the Kansas method: `git cat-file -t` prints `commit`, worktree excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it; never move the production people checkout); `/opt/venv-openstates/bin/os-people`. Gates: Ramon's go names D.C.; Part 0 matched; not within 20 minutes of Sunday 02:00 UTC or a nightly start (02:30, 03:00, 04:00 UTC).
1. `os-people to-database dc --safe`. **Expected: `processed 35 person files, 35 created, 0 updated`, `ran in safe mode, no changes were made`, exit 1 (as every `--safe` run ends), no "went missing" line, no merge line, no touch of any other jurisdiction, and no new jurisdiction rows (D.C. has no municipalities file).** Band: 35 exactly (my derivation from the loader code and the file counts; Colorado, Kansas and New York trials matched the file counts once the municipalities folder was counted: Kansas 496).
2. **Stop and report** if: `created` is not 35 (a difference of 1 or 2 only if you can name the file); any person is "updated" or "went missing"; any line mentions a merge; anything outside D.C. is touched; jurisdiction rows rise at all.
3. Only if the trial is inside the band: the real load once, `os-people to-database dc`, exit 0; then a repeat `--safe` must read `0 created, 0 updated`.
4. After: counts of D.C. people with a membership (expected 35 less any retired or executive person without a legislature-organization membership: I read the real figure; about 13 current members have a legislature membership today) and the whole-table totals (persons +35).

## Rollback
The loader never deletes and has no undo (earlier people-load notes say the same); the trial writes no person rows. A real load that is wrong is not undone automatically: restoring from the restore point needs Ramon's own go in your session. Created rows are new D.C. people only (no existing person is updated in the band), so a stop before the real load costs nothing.

## Not authorized
Any other state or `all`; any other commit; a second real load or a retry; the settings pull (#690), any scrape, refresh or archive; session rows; `replica_routing`; `legbot_replica`; LegBot; Voatz; any broker release or `onboard_jurisdiction`; any recompute; `status: live`; key changes; moving the production people checkout.

## What I check on the Mac afterwards
D.C. people and memberships on the replica against yours (it lags RDS: I say what I could not check), other states unchanged by per-state counts, whole-table deltas equal to D.C.'s alone, `quality_check.py --structural dc` people gate (the unresolved share is not final before the scrape), persons +35. Then `reply-verified-dc-people-...` (NOT A GO).

Tickets: OPEN-1070 (go-live), OPEN-1480 (settings, PR #690), OPEN-146. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
