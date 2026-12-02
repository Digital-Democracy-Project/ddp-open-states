# REQUEST (NOT A GO): Idaho rescrape on the newest image, then the recompute trial (dry run first), Idaho only. 2026-12-02 (Mac side, Onboard New States; OPEN-664, OPEN-834, OPEN-682)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was "Rescrape, then recompute (Recommended)": rescrape Idaho on the newest image, then recompute its scorecard numbers (OPEN-834), Idaho only, trial run first). Nothing below is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (baselines, the image revision, the broker-side counts, the gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (the rescrape), Part 2 (read-only checks of the result), Part 3 (the recompute **dry run**, the "trial"). Stop after Part 3 and report.
3. **Part 4 (any `--commit`) holds** until a second note from me, `reply-verified-idaho-trial-...`, says the trial lines call for one. **I expect Part 3 to show zero changes** (see "What I found"), in which case there is nothing to commit and nothing more to do.

## What I found while writing this (plain words; please read before the go is acted on)
The pop-up chose "rescrape, then recompute", and both steps are cheap and safe, but on the Mac replica **I expect both to change almost nothing**:
* **The OPEN-834 recompute (amendment papers are not versions) is already applied.** Your 11-29 dry run on core `a52c9303` (`f87ff12`) reads `817 bills checked | unchanged=924 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=56`, `diff_baseline_id: set=0 changed=0 cleared=0`: the 56 papers are already not versions and every baseline is already right. The replica agrees (from replica, 12-02): the 56 `Amendment` papers are `is_bill_version = false` with no baseline and no comparison; all 50 `Engrossment 1` papers compare with their own bill's `Bill Text`; the one `Engrossment 2` compares with its `Engrossment 1`; 817 `Bill Text` untouched; last update of those rows 11-27 19:13 UTC (your Idaho refresh commit, `result-dry-runs-ky-md-mo-me-ga-and-idaho-refresh-committed-20261127`). The "before" lines in OPEN-834 (`corrected=50 nulled=56`) therefore no longer apply.
* **The motion rules (OPEN-682, scrapers #145) would not change a single stored label.** All 853 Idaho vote events (all 2026) are stored `passage` today (the scraper hard-coded it). Idaho's rule block (`scrapers/config/motion_classification.yaml`, `id:`) calls a motion passage when it matches `read third time`, `read in full as required`, `read in full`, a whole-bill veto override, or `motion to reconsider passed`. I applied those five patterns (lower-cased) to the 30 distinct stored motion texts: **853 of 853 match**. So after a rescrape the stored labels should still be 853 `passage`. (Approximation: I applied the patterns by hand; the real classifier decides.)
* So what the rescrape is good for: it proves the merged fixes work on the current image against the live legislature pages and refreshes the 2026 data (a bill or vote added since 11-23). The scorecard numbers should come out the same; **a change is a finding, not a failure.**

## Why (plain words)
Idaho is `live` with `replica_routing` true and `legbot_replica` true (LegBot trial ran 12-01, `8ab9ac2`). Fixes merged since Idaho's last load on 11-23 (`id-5f440952e865` on `ddp-scrapers:86`, then re-import `id-c73cf0b57182`): OPEN-682 motion rules (scrapers #145), OPEN-753 session dates (scrapers #210), OPEN-834 amendment papers not versions (core #163), OPEN-895 struck-out text (core #176). Ramon wants them shown to work on a current image before the scorecard step.

## The code (checked by me from git, not from a prod note)
* Latest registered `ddp-scrapers` revision (v119 = `ddp-scrapers:121` per the Project Manager; my proof-read request `6e9b3fa`/`request-image-v119-proof...` may still be unanswered). **Every piece is in v117 and v119:** scrapers #145 (`a3c22a02`) is an ancestor of `2ac6a2717c` (v117), `f9707f439` (v119) and `d695c16a` (v102); core #163 (`9fcf31c6`) and core #176 (`647bb399`) are ancestors of `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` (v117) and of `034a1d5c`; scrapers #210 (`9c3a9756`) is on scrapers main. Use the latest revision; **report the launched task's revision**; if it is older than v117 (`ddp-scrapers:119`) stop before triggering.
* Idaho is on the Fargate loader (manifest `load_on_fargate: true`). The recompute runs on the host from a core checkout: use the core `a52c9303` that ddp-sync already holds (as on 11-29) or the image's core `1a9c27285c`; **both contain #163**; say which one you used.

## Part 0. Read-only, now
0a. **Production baseline** (read-only):
```sql
SELECT s.identifier, count(*) FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:id/%' GROUP BY 1 ORDER BY 1;

SELECT ve.motion_classification::text, count(*) FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:id/%' GROUP BY 1;

SELECT d.version_note, d.is_bill_version, count(*) docs, count(d.diff_baseline_id) with_baseline
FROM ddp_bill_version_document d
WHERE d.bill_id IN (SELECT b.id FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:id/%')
GROUP BY 1,2 ORDER BY 1,2;

SELECT count(*) FILTER (WHERE pv.voter_id IS NULL) unmatched, count(*) person_votes FROM opencivicdata_personvote pv
WHERE pv.vote_event_id IN (SELECT ve.id FROM opencivicdata_voteevent ve
  JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:id/%');
```
**What I read on the Mac replica (12-02; production's numbers win, tell me any difference):** bills: 2026 = **817** (the only Idaho session stored); vote events **853**, all `{passage}`; text rows: `Amendment` f 56 (0 baselines), `Bill Text` t 817, `Engrossment 1` t 50 (50 baselines), `Engrossment 2` t 1 (1 baseline); person votes **45,990** with **0** unmatched; the session rows' 2026 dates read 2026-01-12 to 2026-04-02 (the legislature's own, OPEN-753).
0b. **Broker side, read-only (you read it; do not write):** how many Idaho bills the broker tracks and how many `Motion` rows Idaho has (the Louisiana lesson, 12-02: a state with 0 tracked bills has 0 motions by design, so a scorecard recount has nothing to do), and the date of the last Idaho scorecard check in your notes. **Expected: not measured.** This decides whether the scorecard step below does anything; I do not ask for any broker write.
0c. **Gates** (all must hold before Part 1; say which fail):
* Nothing in flight for Idaho (a state has one run at a time; a manual trigger while it runs answers 409); no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart.
* **Not within Sunday 02:00 UTC.** Idaho has no timing entry in ddp-sync `config/sync_schedule.yaml`, so it falls to the weekly default (Sunday 02:00 UTC with FL and MI); also stay clear of the nightly starts (WA 02:30, USA 03:00, PA 04:00) and of today's Wednesday 12:00 UTC AZ and NC starts. I have no measured duration for an Idaho run; report this one.
* **One heavy load at a time** (your `df508b7` rule): no other state's first load or rescrape running. **Other pending gos that must not overlap this one:** the Montana rescrape (`97b5011`), the Oklahoma retry (`848b8b1`), the Virginia relabel commit (`b988d80`) and the Kentucky three steps once they have a go. Run Idaho after, or between, them, not with them.
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The rescrape (a production step: only under a go naming this note)
* Trigger as on 11-23 and 11-24: `POST /ddp-sync/v1/trigger/openstates-scrape/id?full=true&sessions=2026` (one run, 2026 only; Idaho stores only 2026; do not pass `all` and do not add other sessions). It archives and runs its follow-ups itself (archive on, people refresh on; LegBot is on for Idaho since 12-01, so **the post-archive LegBot step may run for any bill whose text changed: report whether it did and for how many bills**; if a scrape changes no text it should do nothing).
* Report this run's start, end and pipeline time, `failed=`, the task's image revision and the line that proves Idaho's rules ran (the run log's vote-event count).

## Part 2. What I expect after the rescrape (run the same four queries; paste the lines)
| Item | Before (replica 12-02) | Expected after |
|---|---|---|
| 2026 bills | 817 | **817**, or a few more if the legislature added any since 11-23 (fewer is a stop) |
| Vote events | 853, all `{passage}` | **853, all `{passage}`** (every stored motion text matches Idaho's rules; a bill or vote added since 11-23 can raise it; **fewer, or any row labelled something else or empty, is a finding: list the motion texts**) |
| Text rows | Amendment f 56, Bill Text t 817, Engrossment 1 t 50, Engrossment 2 t 1 | **the same**, the rescrape neither deletes text rows nor changes the not-a-version flag |
| Person votes / unmatched | 45,990 / 0 | **the same or higher / 0** (a name that matches no one, e.g. "Haws", "Tanner(14)", is a finding: list it) |
| Session 2026 dates | 2026-01-12 to 2026-04-02 | unchanged |
Then (read-only): `refresh-extraction id --dry-run` and `recompute-diff-order id --dry-run`, exact lines pasted. **Expected: `bills_with_stale_docs=0 stale_docs=0` and `unchanged=924 corrected=0 nulled=0`, `is_bill_version: ... changed=0 not_a_version=56`, `diff_baseline_id: ... changed=0 cleared=0`** (your 11-29 numbers; `unchanged` may be higher if text was added).

## Part 3. The recompute trial (read-only; the dry run is the trial)
`recompute-diff-order id --dry-run` on a core that contains #163 (state which core). **What must match to call the recompute "done, nothing to commit":** `corrected=0 nulled=0`, `changed=0` for both `is_bill_version` and `diff_baseline_id`, `not_a_version=56`. If the lines instead read **`corrected=50 nulled=56`, `is_bill_version changed=56`, `diff_baseline_id changed=50 cleared=56`** (OPEN-834's original "after" numbers), production's rows are still stale, which I do not expect: stop, report, and I post a `reply-verified` note before any commit. Any other non-zero line: stop and report; do not commit.
**The scorecard numbers (mine, after your report):** Idaho's rules are vote-event based (migration 0112): a vote counts when the votes feed marks it `passage`. With all 853 still `passage`, the counted votes should not change. If Part 2 showed a different label count, I will say in the `reply-verified` note whether a broker recount (`backfill_eligible_for_scorecard --jurisdiction ID`, dry run first) is needed, and write it as a separate request on the ddp-broker-py ops-handoff. **I ask for no broker write in this note.**

## Part 4. A commit (HOLDS; probably never needed)
Only after my `reply-verified-idaho-trial-` note and a go that covers it: the usual `recompute-diff-order id --commit`, with a restore point and the exact dry-run lines pasted first, then a second dry run that must read `corrected=0 nulled=0`.

## Stop conditions (stop, write nothing more, report)
A task on a revision older than v117 (119); any `failed` above 0; fewer bills or vote events than before; a vote event whose label is not `passage` or is empty; a new unmatched person vote; the stored text rows or flags changing; a second Idaho run starting; another heavy load running; the host unreachable. Do not retry a failed run; do not trigger a second scrape.

## Rollback
* **Rescrape:** nothing destructive is expected to change; the only data rollback is the RDS restore point you recorded in Part 0 (Ramon's call, not yours).
* **Recompute:** none needed (dry run only); if a commit is ever made, the rows it changed are listed in the command's own list file; keep it.

## Not authorized
Any other state; any session other than 2026; `all`; any commit before my `reply-verified` note; any broker write or backfill; `replica_routing`, `legbot_replica` or any manifest change; a ddp-sync restart or rebuild; any LegBot run beyond what the rescrape's own follow-up does; a full 100-bill LegBot run.

## What I did not verify
Production counts (everything above is from the Mac replica and your 11-29 note); that the real classifier labels all 853 texts `passage` (I applied the patterns by hand, lower-cased); the launched revision; whether Idaho's LegBot follow-up fires after a rescrape that changes nothing; the broker's Idaho tracked-bill and motion counts; why the 11-29 `refresh-extraction` read zero when 189 doubled-letter versions were expected (OPEN-895; `f87ff12` leaves that open).

Tickets: OPEN-664, OPEN-834, OPEN-682, OPEN-753, OPEN-895; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
