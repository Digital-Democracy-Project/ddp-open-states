# REQUEST (NOT A GO): Kentucky, three steps in order: rescrape (2026RS), relabel the stored actions, recompute the stored comparisons; SB 19 and HB 638 left out of any change. 2026-12-02 (Mac side, Onboard New States; OPEN-667)

This is a request, not a go, and I quote none. The Project Manager session writes the go and quotes Ramon's words (his pop-up answer of 12-02 was "Run the three steps, decide the two bills later (Recommended)"). Nothing below is run until a go in your session names this file. The scorecard re-check that belongs on the broker host is a short companion note on the ddp-broker-py branch (named at the end).

## What I need from you
1. **Now, read-only:** Part 0 (baselines and the two bills' rows), and the two dry runs of Parts 2 and 3 (they change nothing; they tell us what is left to do).
2. **Only under a go naming this note:** Part 1 (the rescrape), then the Part 2 relabel commit, then the Part 3 recompute commit, each only if its dry run shows what this note says it must.
3. After each step: the exact lines and a one-line `done` note with the end time.

## Why (plain words), and what I found
Kentucky is `status: live`, `replica_routing` true, `legbot_replica` true (manifest merged `a0d9eca0`). Ramon wants the data brought fully up to date with every merged Kentucky fix. **Reading it from git and the notes, almost all of it is already applied:**
* All ten Kentucky fix PRs are in image v102 (and in v117 and v119): scrapers #143 (OPEN-688), #149 (OPEN-689), #216 (OPEN-760), #274 (OPEN-852); core #139 (OPEN-773), #158 (OPEN-845), #178 (OPEN-906), #192 (OPEN-947: a signature is not passage), #193 (OPEN-946). I checked each merge is an ancestor of scrapers `d695c16a` / core `1ffc3f54` (v102), of scrapers `2ac6a2717c` / core `1a9c27285c` (v117) and of scrapers `f9707f439` (v119).
* **Between v102 and v119 nothing changed for Kentucky:** `git diff` of scrapers `d695c16a..f9707f439` over `scrapers/ky`, `classify_motion.py` and `motion_classification.yaml` touches only other states' blocks (ks vt sd co ak sc nj oh ca); core `1ffc3f54..1a9c27285c` leaves `openstates/ddp_states/ky.py` unchanged.
* Your own note `031c99a` (11-28 19:46 to 19:47 UTC): **`relabel ky` committed (480 actions, passage to none) and `recompute-diff-order ky` committed (478 corrected)**, each followed by a trial reading 0. The replica's newest Kentucky write is **2026-11-28 19:46:46 UTC**, exactly that relabel.
**So I expect all three steps to be no-ops**, and the note is built to prove that: each step runs its dry run first and commits only what the dry run shows, against the numbers below. A dry run that shows more than expected is the finding Ramon should see, so it is a **stop**, not a commit.

## The code
* **Image:** the latest registered `ddp-scrapers` revision (v119 = `ddp-scrapers:121` per the Project Manager; my proof read `6e9b3fa` was not yet answered when I wrote this). Any image from v102 on carries the Kentucky fixes; **report the launched task's revision**; stop if it is older than v102 (`ddp-scrapers:104`).
* **Relabel and recompute:** run from the throwaway core worktree, as on 11-28 (`4bfb2f1`) and 12-02 for Virginia (`f5ffee8`): core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` detached, `PYTHONPATH` at it. **Prove the rule is present:** `git rev-parse HEAD` equals that commit; `git merge-base --is-ancestor 397cc949 HEAD` and `git merge-base --is-ancestor 9793a807 HEAD` succeed (core #192 and #158); `grep -n classify_action openstates/ddp_states/ky.py` prints the function. Paste the lines.
* Kentucky's load runs inside ddp-sync's container (`load_on_fargate: false`), core `034a1d5c` (rebuilt 12-01), which carries all five core fixes.

## Part 0. Read-only, now
0a. **Baseline on the production database:**
```sql
WITH s AS (SELECT id FROM opencivicdata_legislativesession
           WHERE jurisdiction_id LIKE '%state:ky/%' AND identifier='2026RS')
SELECT (SELECT count(*) FROM opencivicdata_bill WHERE legislative_session_id IN (SELECT id FROM s)) bills,
       (SELECT count(*) FROM opencivicdata_voteevent WHERE legislative_session_id IN (SELECT id FROM s)) vote_events,
       (SELECT count(*) FROM opencivicdata_voteevent WHERE legislative_session_id IN (SELECT id FROM s) AND 'passage'=ANY(motion_classification)) passage_vote_events,
       (SELECT count(*) FROM opencivicdata_billaction a JOIN opencivicdata_bill b ON b.id=a.bill_id WHERE b.legislative_session_id IN (SELECT id FROM s)) actions,
       (SELECT count(*) FROM opencivicdata_billaction a JOIN opencivicdata_bill b ON b.id=a.bill_id WHERE b.legislative_session_id IN (SELECT id FROM s) AND 'passage'=ANY(a.classification)) passage_actions,
       (SELECT count(*) FROM opencivicdata_billaction a JOIN opencivicdata_bill b ON b.id=a.bill_id WHERE b.legislative_session_id IN (SELECT id FROM s) AND 'passage'=ANY(a.classification) AND a.description ~* '(signed by|enrolled|delivered to|received in)') signature_labelled_passage,
       (SELECT max(updated_at) FROM opencivicdata_bill WHERE legislative_session_id IN (SELECT id FROM s)) newest_bill_write;
```
**What I read on the Mac replica today (12-02, not production; your numbers win, tell me any difference):** bills **1,737**; vote events **886**; passage vote events **827**; actions **12,393**; passage actions **1,075**; signature-labelled passage **0**; newest bill write **2026-11-28 19:46:46 UTC**. Kentucky's session list is `2026RS` only (no 2027 session exists yet; Kentucky convenes in January 2027).
0b. **The two bills, before (SB 19 and HB 638, session 2026RS):** run and **keep** this output (it is the proof that nothing changed for them):
```sql
WITH s AS (SELECT id FROM opencivicdata_legislativesession WHERE jurisdiction_id LIKE '%state:ky/%' AND identifier='2026RS'),
bb AS (SELECT id, identifier FROM opencivicdata_bill WHERE legislative_session_id IN (SELECT id FROM s) AND identifier IN ('SB 19','HB 638'))
SELECT bb.identifier, 'vote' kind, ve.start_date::text d, ve.motion_text t, ve.motion_classification::text c, ve.result r,
       (SELECT count(*) FROM opencivicdata_personvote pv WHERE pv.vote_event_id=ve.id)::text n
FROM bb JOIN opencivicdata_voteevent ve ON ve.bill_id=bb.id
UNION ALL
SELECT bb.identifier, 'action', a.date::text, a.description, a.classification::text, '', a."order"::text
FROM bb JOIN opencivicdata_billaction a ON a.bill_id=bb.id
UNION ALL
SELECT bb.identifier, 'version', coalesce(v.date,''), v.note, v.classification::text, '', ''
FROM bb JOIN opencivicdata_billversion v ON v.bill_id=bb.id
ORDER BY 1,2,3,4;
```
Also report the md5 of that whole output. **What I read on the replica:** SB 19 has **2 vote events**, both `{passage}`, result pass (Senate 2026-03-11 "PASS SB 19", House 2026-03-27 "Pass"; 32-0 and 85-3), a "3rd reading, passed" action in each chamber labelled `passage, reading-3`, and the two "enrolled, signed by ..." actions with **no label**; HB 638 has **0 vote events** and only three actions (introduced, two committee referrals), because it stopped in committee. (I could not find what the pending question about these two bills is: the only place the two names appear together on the ticket is the LegBot text finding about invented background on one-sentence bills, comment 24825. They are excluded either way.)
0c. **Gates** (all must hold before Part 1; say which fail): nothing in flight for Kentucky (one run at a time; a manual trigger while it runs answers 409); no ddp-sync job in the last 10 to 12 minutes; no ddp-sync restart; **not within Sunday 02:00 UTC** (Kentucky has no timing entry, so it runs weekly Sunday 02:00) and not so that it overlaps a nightly start (WA 02:30, USA 03:00, PA 04:00; confirm in ddp-sync `main`); **one heavy load at a time and no other database write in flight**: the other gos written today (Montana rescrape and old-row clean-up, Oklahoma's one retry, Virginia's relabel commit) must each be finished or not started, **Kentucky goes after them, not beside them**; record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The rescrape (a production step: only under a go naming this note)
* Trigger as on 11-24: `POST /ddp-sync/v1/trigger/openstates-scrape/ky?full=true&sessions=2026RS` (one run; 2026RS only; do not pass `all`). The 11-24 run took 1,094 s (`ky-89d23d661f7a`, core `70146fac`); **report this run's start, end, pipeline time, the launched revision and `failed=`.** It archives and runs its follow-ups itself (archive on). LegBot is on for Kentucky: **say whether the run starts LegBot work for changed bills** and how many; I expect none, because I expect no bill to change.
* **SB 19 and HB 638 cannot be skipped by a scrape** (it walks every bill). What is required instead is that **their rows are identical afterwards** (Part 4's proof).
**Expected after (from the replica; the source may have moved since 11-24, so a small change is possible and must be reported, not corrected):** bills **1,737** (unchanged, or a few more if Kentucky's site lists new bills); vote events **886** and passage vote events **827** (unchanged); actions **12,393** and passage actions **1,075** (unchanged); signature-labelled passage **0**. **Stop if** passage actions or passage vote events fall, signature-labelled passage rises above 0, bills drop, or `failed` is above 0.

## Part 2. The relabel (dry run first; commit only if it matches)
2a. `PYTHONPATH=<worktree> os-text-extract relabel ky --dry-run --list <path>/ky-relabel-dry-20261202.csv` (no `--commit`, no `--session`, `all` not allowed).
**Expected: `actions changed=0`, `bills changed=0`** (the 480 were committed on 11-28; the rescrape writes the labels the rule already gives). Paste the exact lines, the list's row count and md5.
2b. **If it reads 0 and 0: there is nothing to commit; do not run `--commit`.** If it reads anything else: **stop and report** (which kind of change, how many, per session, and the first ten rows; check that neither SB 19 nor HB 638 is in the list). I answer with a `reply-verified` note that names the new expected numbers; **no commit until then and a go that covers it.** (For reference, the 11-28 shape was `actions changed=480`, all `passage -> (none)`, `latest_passage_date=69` bills' computed field.)

## Part 3. The recompute of the stored comparisons (dry run first; commit only if it matches)
3a. `PYTHONPATH=<worktree> recompute-diff-order ky --dry-run`. **Expected: `1707 bills checked | unchanged=2561 corrected=0 nulled=0`, baselines 0** (your 11-28 trial after the commit, `031c99a`; the stored version count 2,561 may be higher if the rescrape added versions). Also `refresh-extraction ky --dry-run`: expected `stale_docs=0 diffs_would_change=0`. Paste the exact lines.
3b. **If it reads `corrected=0 nulled=0`: nothing to commit.** Anything else: **stop and report** (do not commit); same rule as Part 2.

## Part 4. Proof the two bills did not change (after Part 3)
Run query 0b again: **the output must be identical, row for row, to the one you kept (same md5).** Also confirm neither bill id appears in any relabel or recompute list file. **A difference is a stop**: report both outputs, change nothing (a legitimate source change on the legislature's site is possible; Ramon decides).

## Stop conditions (stop, write nothing more, report)
A task on a revision older than v102; any `failed` above 0; any Part 1 count falling, or signature-labelled passage above 0; any dry run above its expected numbers; any change to the SB 19 or HB 638 rows; a second Kentucky run starting; another heavy load or another production write starting in the window; the host unreachable. Do not retry a failed run; do not trigger a second scrape.

## Rollback
* **Rescrape:** no code or label changes are expected, so there is nothing of ours to undo; the only rollback of stored data is the RDS restore point you recorded in Part 0 (Ramon's call, not yours).
* **Relabel or recompute** (only if a commit is ever authorized by a later note): `--undo` from that run's list file (the list is the audit record; never overwritten). Not part of this request.

## What I check on the Mac side afterwards
Re-read Kentucky on the replica after replication: the Part 0a counts and the 0b rows for the two bills; `validate_bill_stages --jurisdictions ky` through the Mac api-v3; `quality_check.py --structural ky --api-url`; and post the result on OPEN-667. The scorecard re-check is on the broker host: companion request on ddp-broker-py `notes/ops-handoff`, `request-kentucky-scorecard-recheck-after-rescrape-OPEN-667-20261202.md` (read-only; not a go).

## Not authorized
Any other state; any session other than 2026RS; `all`; any commit in Part 2 or 3 beyond what a `reply-verified` note names; any change to SB 19 or HB 638; a recompute of any other state; a refresh; the manifest rollout; `legbot_replica` or `replica_routing`; any ddp-sync restart or rebuild; any broker write.

## What I did not verify
Production counts (everything above is from the Mac replica and your 11-28 notes); this run's duration; the launched revision; whether the 11-29 02:00 UTC weekly Kentucky run ran (the replica shows no Kentucky write after 11-28 19:46:46 UTC, which fits either no change at source or no run: I did not read ddp-sync's log); what the pending decision about SB 19 and HB 638 is (see 0b).

Tickets: OPEN-667 (and the ten fix tickets named above); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
