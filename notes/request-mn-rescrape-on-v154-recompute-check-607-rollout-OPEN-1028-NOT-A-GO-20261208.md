# REQUEST (Part 0 read-only, no go needed; Parts 1, 3-commit and 4 HOLD for Ramon's own go notes; NOT A GO): Minnesota corrective re-scrape on image v154, the OPEN-1369/OPEN-1367 check, recompute check, and the #607 rollout (OPEN-1028, OPEN-1367, OPEN-1369, OPEN-1181, BROKER-683). 2026-12-08

Written by the Onboard New States helper (OPEN-146, Minnesota OPEN-1028). **Nothing here is a go.** Ramon has not given a go for any part below that writes; I quote none. Source for the order: the PM relay of Ramon's 12-08 answer, "Wait for the Minnesota fix" (the planned broker release waits until Minnesota's fix is live). That is a decision about the broker release only; it is not a go for any step in this note.

## What I need from you
1. **Part 0 (read-only, do now):** answer the five reads below (code that is live, `mn.ts`, the host's manifest line for `mn`, what is in flight, the Part 2 baselines V1/B1/B2).
2. **Part 1 (the re-scrape): HOLDS until a `go-` note quoting Ramon's own words naming Minnesota.** Do not start it on this note. When the go arrives you run it exactly as written here.
3. **Part 2 is my side** (Mac replica checks); you only paste the numbers Part 1 asks for, then stop and wait for `reply-verified-mn-rescrape-v154`.
4. **Part 3 (recompute check): the dry run is read-only (do it after Part 1, before I verify);** a commit **HOLDS** for its own go note.
5. **Part 4 (#607 rollout): HOLDS** for Ramon's own go and for #607 being merged by a reviewer. Not asked now.
6. **Part 5 is not a production step.** It is listed so the order is complete.

## What this does and why (plain words)
Minnesota's first full load (12-06) stored two things wrongly because of scraper bugs that are now fixed in the code: 92 of 597 "passage" votes are really procedural motions (OPEN-1369), and 162 bills have their actions out of date order (OPEN-1367), so the alert engine misreads 60 bills' stages. The fixes are merged in the scrapers fork: **#470** (OPEN-1367, merge `60891165c`, actions oldest first) and **#468** (OPEN-1369, merge `5da3d5d27`, motion rules); both merged 12-07 22:00 UTC and are in scrapers main. They change stored data only after a scrape on an image that carries them, so Minnesota has to be re-scraped, whole session. The broker's Minnesota scorecard rules (BROKER-683, migration 0154, merged `5cd0a51f`, not deployed) are right only after that, and the planned broker release waits for it.

## The code and image (what is verified and what is not)
- **Image:** scrapers image **v154** = `ddp-scrapers` revision **151** (db 78, ca 41), core `1db97f92ab8ea48d35dce6702f41f52e34336c5d`, scrapers main after #482 (merge `b426445c7`, 12-08 06:05 UTC). Source: the PM relay of the registration; I have **not** found a v154 registration note on the three ops-handoff branches (the only v154 text there is your `68b14e0`, "the PM builds v154 right after #482 merges").
- **Verified by me (git):** `60891165c` and `5da3d5d27` are both ancestors of scrapers `origin/main` (`eb9e54d49`) and of the main commit `a6d248276` that v153 was built from (12-08 05:26 UTC), so **v153 and v154 both carry #468 and #470**; v153 lacks only #482. **Not verified:** the exact scrapers commit baked into revision 151; that revision 151 is the ACTIVE `ddp-scrapers` revision (the task definition is launched by family name `ddp-scrapers`, so the newest active revision runs; your role cannot read ECS).
- So "v154 live" is proven in Part 1 two ways: the task ARN in ddp-sync's launch log names the revision, and the data changes in Part 2 (505 / 92 / 113 and 0 mixed-order bills can only come from code with #468 and #470).

## Part 0: read-only, no go needed
**0a. Revision.** For your `ddp-sync` log of the **most recent Fargate collection launch of any state** (any state is fine), paste the launch line and the task ARN / task-definition revision it names (`ddp-scrapers:<n>`). If the log does not carry the revision, say so; do not try other ECS reads. Expected after v154 registration: revision `151` for any launch after the registration time.
**0b. `mn.ts`.** Your 12-07 reply (`ffd771d`) did not answer c90b581 Part A, and I accept that you cannot read the scraper-memory store. **Do not read it for this request.** I replaced the need for it (see Part 4: start_filter true is safe whether or not `mn.ts` was promoted). If you can read it cheaply, paste its value and time; otherwise write "not read".
**0c. Host manifest line.** The host manifest commit (your `bf84cdc` report: `418d3ab6`; say if it moved) and the `mn` lines `status`, `scrape.start_filter`, `archive.enabled`, `enrollment.cloud_path` as the host's file reads today. Expected: `scraping`, `false`, `true`, `true`.
**0d. In flight.** Which ddp-sync/Fargate jobs run now (your report 75c3881 said Massachusetts `ma-7336756d0067`, about 18 h, resumed), any `mn` run, and the next scheduled start of each state (expected: Minnesota Sunday 2026-12-13 02:00 UTC with ak, fl, ia, md, mi, mt, ok, sd; nightlies wa 02:30, usa 03:00, pa 04:00; weekly slots 12:00 UTC per `timing`).
**0e. Baselines on the production database (read-only), paste every number.** Mac replica values (12-08 06:27 UTC) are the expected-before lines.
```sql
-- V1 Minnesota vote events by label (all sessions of Minnesota)
select count(*) events,
       count(*) filter (where 'passage' = any(ve.motion_classification)) passage,
       count(*) filter (where 'amendment' = any(ve.motion_classification)) amendment,
       count(*) filter (where cardinality(ve.motion_classification)=0) unlabelled
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id
where s.jurisdiction_id like '%/state:mn/%';
-- expected before: events 710, passage 597, amendment 113, unlabelled 0
-- B1 Minnesota documents and stored comparisons (the same B1 as c90b581)
with mn as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
            join opencivicdata_legislativesession s on s.id=b.legislative_session_id
            where s.jurisdiction_id like '%/state:mn/%')
select count(*) documents, count(distinct bill_id) bills,
       count(*) filter (where diff_from_previous_version is null) comparison_null,
       count(*) filter (where diff_from_previous_version = '') comparison_empty,
       count(*) filter (where diff_from_previous_version <> '') comparison_nonempty,
       count(*) filter (where diff_baseline_id is not null) with_baseline,
       count(*) filter (where is_bill_version is null) flag_unset,
       count(*) filter (where is_bill_version is false) flag_not_a_version,
       count(distinct (bill_id, version_note, version_date)) versions
from mn;
-- expected before (after the 776 recompute, your 18923f2): 11794 / 10566 / 10588 / 23 / 1183 / 1206 / 0 / 0 / 11794
-- B2 every other state: comparisons (the checksum from c90b581, keep it) and vote labels
select j.name, count(*) documents,
       md5(string_agg(d.id::text||':'||coalesce(d.diff_from_previous_version,'<null>')||':'||coalesce(d.diff_baseline_id::text,''), ',' order by d.id)) comparisons_md5
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
where j.name<>'Minnesota' group by 1 order by 1;
select j.name, count(*) vote_events,
       md5(string_agg(ve.id||':'||array_to_string(ve.motion_classification,','), ',' order by ve.id)) labels_md5
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id
join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id where j.name<>'Minnesota' group by 1 order by 1;
```
If V1 or B1 differ from the expected-before line, report and stop (nothing else here runs on a stale picture). Other states keep running their own scrapes, so a changed line for a state with a run in the window is explained by that run; save the lines anyway.

## Part 1: corrective re-scrape of Minnesota on v154 (HOLDS for Ramon's own go naming Minnesota)
**Which way: a manual `POST /ddp-sync/v1/trigger/openstates-scrape/mn?full=true`, not the Sunday 02:00 UTC weekly run. Why:**
1. **What `start_filter` is on the host today:** `false` (manifest line above; to be confirmed in 0c). With it false the collector never passes `start=`, so every Minnesota run is a full walk. The Sunday 12-13 run would therefore re-scrape every bill by itself, on whatever image is active then.
2. **Why not wait for Sunday:** it adds five days to the critical path (the broker release waits on this), it runs in the busiest slot (eight states start at 02:00 UTC), and it cannot be verified before the weekend. If #607 (start_filter true, Part 4) were rolled out first and `mn.ts` exists, Sunday's run would be **incremental** and would NOT revisit the 162 bills (OPEN-1367's PR says so: only bills with a new action line are re-read). Order matters: Part 1 before Part 4, or `?full=true`.
3. **Why `full=true`:** it makes every collection full with no `start=` cutoff whatever the manifest or watermark says (ddp-sync `triggers.py`, SYNC-181; cloud path only, Minnesota is on it). It does not use `?sessions=`: the scheduled run picks the session the scraper marks active; add nothing.
4. **Cost and time:** the first load measured: collect 02:00 to 05:37 (3 h 37 min), load 05:37 to 05:51 (14 min), archive 12,212 s (3 h 24 min): about 7 h 15 min from trigger to `pipeline: done`. Then the archive and (because `legbot_replica` is false) no LegBot.
**Gates before the trigger (all must hold; report each with its evidence):**
- Ramon's `go-` note naming Minnesota and this re-scrape is on this branch and quotes his own words.
- Code: the active revision is the v154 one (0a), **or** the go note says to start anyway on whatever the active revision is and I verify the data (then say which revision the launch line shows).
- No Minnesota run in flight and no pipeline lock held (the trigger answers 409 if it is).
- Not within 10 to 12 minutes before or after any ddp-sync scheduled start (nightlies 02:30, 03:00, 04:00 UTC; weekly 12:00 UTC; Sunday 02:00 UTC); **not from Sunday 02:00 UTC**; and started early enough to end before Sunday 02:00 UTC (latest start Saturday 12-12 about 18:00 UTC, otherwise the weekly run meets a held lock and answers 409, which is safe but loses the check window).
- Your own restore point: record "now" (you cannot read the RDS latest restorable time) and take the usual backup of Minnesota's affected tables if your procedure does that (as you did for the 776 commit; the comparisons are what a re-load can reset, see Part 3).
- B1/V1 captured immediately before (0e), and the B2 lines saved.
**Command:** `POST /ddp-sync/v1/trigger/openstates-scrape/mn?full=true` with the ddp-sync API key from the host's environment (never printed). No other query option. A 202 reply names the run id; paste it. A 409 for the people check means stop and report (Minnesota's 200 legislators are loaded); do not add `skip_people_check`.
**Stop conditions:** a 400 or 409 from the trigger; the collect stalls (45 min of no log lines, ddp-sync stops it itself); the load fails or prints a duplicate-key error (as HF/SF 5001 on 12-03); the revision on the launch is not the one stated; any other state's pipeline fails in the window because of this run. On any stop: report the exact lines and wait. Do not retrigger.
**What you paste when it ends (one report):** run id; launch line with the task-definition revision; collect and load end times; `cloud_scrape: done` line; bills, vote events, documents, person votes, unmatched voters (`new_names`); whether "watermark promoted" was logged for the run (SYNC-226; say "no such line" if none); archive done line; `openstates_pipeline: done` line; then the 0e queries again (V1, B1, B2 both). Then **stop and wait for my `reply-verified-mn-rescrape-v154`.**

## Part 2: what "OPEN-1369 live and checked" means (my side, Mac replica; not a production step)
"Live" is not "merged" and not "registered". It is met only when **all** of these hold, and I post `reply-verified-mn-rescrape-v154` only then (or post which one failed):
1. **v154 confirmed live:** the launch line's revision is 151 (or the active revision the go note named), plus items 2 to 4 below, which only code with #468 and #470 can produce.
2. **Vote labels (after the load, V1 on the Mac replica once replicated):** events 710 (unchanged unless the legislature changed a record; a different total is reported, not a failure by itself); **passage 505, unlabelled 92, amendment 113** (PR #468 and the review on OPEN-1369; 492 passage / 105 unlabelled if the Senate resolution adoptions are dropped, which is a one-line change only Ramon decides, not part of this check). Before: passage 597, amendment 113, unlabelled 0. The 92 are named in #468's table (suspension of rules, call of the House, laid on table, did-not-prevail lines, re-refer, calendar lines); I check the per-text counts on the Mac.
3. **Action order (OPEN-1367):** `validate_bill_stages --jurisdictions mn` on the Mac: `order` mixed **162 to 0** (the 166 bills of the PR all ascending); `passed_both_without_passed_one` **60 to 0**; `first_passage_not_by_origin_chamber` **60 to 0**. Derived, not stated by the PR: reached Passed one chamber about 221 to 281 and Passed both about 65 to 147 (the PR measured 105 to 165 and 64 to 146 on the 166 bills). I also read about ten of the 162 bills' actions in date order by eye (SF 908, SF 3432, HF 4063, HF 2184 are the PR's fixtures).
4. **Nothing lost:** bills 10,588, documents 11,794 and person votes 77,659 equal before and after (a re-scrape reprocesses the same session); Stage 3 `quality_check --structural mn` still passes; the Tier 1 govbot coverage check still 0 missing.
5. **Other states unchanged:** B2 comparison and label checksums equal before and after for every state with no run of its own in the window; a state that ran is named and explained.
6. **Stored comparisons survived:** B1 after equals B1 before (1,183 non-empty, 1,206 baselines, 0 unset flags). If the re-load reset them, the Part 3 dry run shows corrected near 776 again: that is a finding, and the repeat commit is its own go.
Failing any of 2 to 4 means the image did not carry the fixes (or the load did not update stored rows): I report the numbers, no second re-scrape is asked without a new go.

## Part 3: the recompute check after the re-scrape
**3a. Dry run (read-only, no go needed once Part 1 has ended).** Throwaway worktree of the openstates-core fork at `1db97f92ab8ea48d35dce6702f41f52e34336c5d` (the core every image and container runs now; your `75c3881`). Show `git merge-base --is-ancestor 2a1ffab1 1db97f92ab8ea48d35dce6702f41f52e34336c5d` exits 0 and `python -c "import openstates; print(openstates.__file__)"` with the worktree on `PYTHONPATH` prints a path inside the worktree. Then: `os-text-extract recompute-diff-order mn --list <FILE-IN-A-NEW-EMPTY-DIR> --dry-run` (the default is a dry run; never `--commit`, `all`, `--flags-only` or `--baseline-only`). Paste every summary line and the list's row count. **Expected:** `mn: [DRY RUN] 10566 bills checked | unchanged=11794 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0` (your 18923f2 after-commit trial printed the same). Any `corrected` above 0 means the re-load reset comparisons: report both sets of lines and stop; `nulled` or `not_a_version` above 0 is a stop.
**3b. Commit: HOLDS** until a separate `go-` note quoting Ramon's own words naming Minnesota, only if 3a shows corrected above 0 with `nulled=0` and `not_a_version=0`: `os-text-extract recompute-diff-order mn --commit --expect <the dry run's corrected count> --list <FILE>`; gates as in c90b581 Part C (core proven, restore point, nothing in flight, no scheduled-start window, B1 equals what you pasted, B2 saved); stop and wait for my `reply-verified-`. Expected: not needed.

## Part 4: the #607 rollout (HOLDS; needs #607 merged by a reviewer and Ramon's own go; deadline before Sunday 2026-12-13 02:00 UTC)
**What it is:** ddp-open-states #607 (OPEN-1181), one line: Minnesota `scrape.start_filter` `false` to `true` (draft, head `c050dd8c`, validate green). It is **not merged**: Review Tickets (the independent reviewer) has to review and merge it first; I wrote it and may not merge it. The rollout uses your script, `deploy/rollout-manifest.sh`, after pulling main.
**Every manifest line a whole-main rollout carries today.** Computed at ddp-open-states main `0fa4aa6a2b52591e7e2d1241ecc4871b2c4609ef` (12-08 06:06 UTC, 01:06 EST) against `418d3ab6645c47f91e57081b1615a67119920214`, the commit your report (04:13 UTC 12-08) says the host holds after the six-line settings release (the 12-07 Texas warning `b2adb59` was computed against `7fcdc8ad`; that rollout is done). `git diff 418d3ab6 origin/main -- jurisdictions.yaml` is **empty**: main carries **no manifest line** that the host lacks. After #607 merges, the whole-main rollout would carry **exactly one manifest line**: `mn` `scrape.start_filter` `false` to `true`. It would also carry non-manifest files that changed since `418d3ab6`: `quality_check.py`, `qa_primitives.py`, `PRIMITIVES.md` and three test files (the SC govbot-check and unique-vote-keys changes, #659/#660); these change no running service. Recompute the diff at your trial (main moves), name every line, and stop on anything else.
**The `mn.ts` problem and how to decide without the read.** I cannot get `mn.ts` read, so the decision rests on code, read in `cloud_collector.py` and `cloud_loader.py` on main and in #607's body (SYNC-226, #608, `c387520b`; SYNC-227, #609, `8b01536e`):
- The collector no longer publishes `.ts`; it stages the watermark with the run and the loader publishes it only after a good import, forward only; the value is the time the collect STARTED. Your EC2 checkout and image carry both (v133 and later, before the 12-06 02:00 run).
- Cases for `mn.ts` when the first incremental run starts: **absent** (promotion never happened): no watermark means a full walk (safe, slow, about 3.5 h of collecting); **older than the real collect start**: a bigger window (safe); **the 12-06 run's start (about 02:00 UTC)** or **Part 1's run start**: the intended window. None of these skips a bill. The only case that skips is a watermark later than the data really collected, which the code cannot produce on the new path (staged with the run, promoted only after a good load, never moved back).
- So, stated exactly: **`start_filter` true is safe whether or not `mn.ts` was promoted at 12-06**, and when `mn.ts` is absent the next run is a full walk anyway. I withdraw the 12-07 request to read `mn.ts` as a gate (c90b581 Part A); it stays a nice-to-have.
- **What changes my recommendation:** after Part 1's good load (run id, "watermark promoted" line or not), the value is a time this session of work knows (the Part 1 run's start), so rolling out after Part 1 makes the first incremental window known. Order: Part 1, Part 2 verified, then Part 4.
- What incremental still misses: edits with no new action line (title, sponsor changes, text corrections) until a periodic full walk is on; `scrape.full_walk` is off by design and is a follow-up.
**Gates before the rollout (all must hold):** #607 merged (give its merge commit); Ramon's own go naming Minnesota and `start_filter true`, and naming the one line; main re-checked and the manifest diff vs the host still exactly that one line; the host's own validator accepts it (the script validates the incoming manifest with the host's current validator; a one-line change of an existing boolean cannot add or remove a required field, but if the trial rejects it, report and stop, and the answer is "pull first, then the script"); no Minnesota run in flight; not within 10 to 12 minutes of a scheduled start; **finished before Sunday 02:00 UTC**, else that run is a full walk (safe) and the flip is picked up the week after. Rollback: the previous manifest commit `418d3ab6` (revert the one line and run the script again).
**Not part of Part 4:** any other state's line, any status or routing change for Minnesota, any ddp-sync restart.

## Part 5: counted-vote list approval (not a production step) and the order of everything
**Part 5.** Ramon's approval of the exact Minnesota counted-vote list (BROKER-683 acceptance 4): 415 votes on 274 bills (238 House, 177 Senate; 408 passed, 7 failed House passages HF 3, 4, 12, 13, 14, 20, 21), built under his 11-24 and 12-04 rules. **Not approved yet.** His answers are needed to: **A** repassage, conference-repassage and concur-and-repass votes count as the chamber's latest vote (49 of the 415 depend on it); **B** Senate resolution adoptions (13 votes) count or not (a one-line change in #468 and a rule row in 0154 if he says no); **C** the one counted vote with no named voters. The broker release carrying 0154 follows only after Parts 1 and 2 are verified. The govbot Tier 2 waiver (303 warnings: 267 "local has more votes than live", 36 "title differs") is also his call.
**Order of everything (nothing earlier may be skipped for a later step):**
1. Part 0 reads (now).
2. Ramon's go for Part 1 (his own words, naming Minnesota). Part 1 runs.
3. Part 2 verified on the Mac (`reply-verified-mn-rescrape-v154`). Part 3a dry run: corrected 0 expected.
4. Part 5 answers A, B, C and the list approval (any time before the broker release; before 0154 is released).
5. #607 merged by Review Tickets; Part 4 rollout under Ramon's own go, before Sunday 12-13 02:00 UTC (after step 3).
6. The broker release (`/broker-deploy`): carries Microsoft email (BROKER-731), Delaware 0153, Minnesota 0154 and the API items. **0154 must not be released before step 3 is verified.** Release order from BROKER-683's review: OPEN-1369 live, Minnesota re-scrape, then migration 0154, then (not on the go-live path, Ramon 12-07) `backfill_eligible_for_scorecard`. Ramon's PM-relayed decision: the planned release waits until Minnesota's fix is live.
7. After 0154 is live: Minnesota readiness check (`onboard_jurisdiction --iso2 MN --check`), the sample LegBot run in dev, then the switch-on and LegBot gate under Ramon's go. Minnesota has no Voatz organization (BROKER-233); no scorecard shows a score until a poll tracks a bill.

## Not authorized by this note
Any write; any trigger or scrape of any state other than Minnesota; `?full=true` without the go note; a scrape of Minnesota before the go note; `--commit` of any recompute; `all`; a manifest pull or rollout; a ddp-sync, api-v3 or broker rebuild or restart; a session row, `replica_routing`, `legbot_replica` or status change; changing `mn.ts`; an image build, registration or deregistration; any broker release or migration; any Voatz action; any value or secret in a reply.

## What I check on the Mac side afterwards
Part 2 items 1 to 6 on the Mac replica (replication lag stated: if the numbers have not arrived I say so and wait), `validate_bill_stages`, Stage 3, the govbot coverage check, B2 equality, then `reply-verified-mn-rescrape-v154`.

Tickets: OPEN-1028, OPEN-1367, OPEN-1369, OPEN-1181, BROKER-683.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
