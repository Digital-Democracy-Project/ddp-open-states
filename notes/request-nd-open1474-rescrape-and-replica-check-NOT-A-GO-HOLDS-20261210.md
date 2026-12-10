# REQUEST (NOT A GO, holds for Ramon's own go): North Dakota rescrape after scrapers PR #524, plus read-only replica checks (OPEN-1474, OPEN-663)

Written 2026-12-10 by the Votebot Upgrades session. **Nothing here is a go.** Part 0 and Part 1 are read-only and may be done any time. Part 2 (the rescrape) starts only on a go note that quotes Ramon's own words naming North Dakota. No hosts, no secrets, no commands that change anything outside Part 2.

## What I need from you
1. **Part 0 (read-only, now): is the image North Dakota will run carrying the fix?** The fix is scrapers PR #524, merge commit `083b224c9a1c00ab9e365fc850441917caa772fc` (merged 2026-12-10 01:59 UTC; it is the newest commit on scrapers `main`). The newest image I know of, `ddp-scrapers:v164` (revision 161, PM note "update-pm-v164-registered-image-facts"), carries scrapers `ce80e30b`, which is OLDER than #524, so v164 does NOT have it. Please read and tell me: (a) the task-definition revision and image tag that the next North Dakota run launches (ddp-sync launches by family name, so it is the newest active revision of `ddp-scrapers`), if you can read it; if you cannot, say so and Ramon must confirm it; (b) the scrapers commit that image logs at start-up (`scraper image: scrapers=<sha> core=<sha>`, OPEN-1478), and the result of `git merge-base --is-ancestor 083b224c <that scrapers sha>` (exit 0 = carries it). If it is not an ancestor, **stop and say so; do not run Part 2.**
2. **Part 0 timing gates (read-only):** no scrape, archive, load or ddp-sync job running or finished in the last 10-12 minutes; and we are not close to North Dakota's scheduled Sunday 02:00 UTC start (the next one is 2026-12-13 02:00 UTC, session 69). If the start is within the hour, wait; the lock refuses the scheduled run while a manual one holds it.
3. **Part 1 (read-only, now): the BEFORE numbers.** Run the two read-only queries below against the production database (the Mac replica gave the numbers shown; production should match) and paste what you see.
4. **Part 2 (HOLDS for Ramon's own go):** ONE North Dakota rescrape-and-load of session 69, once, **no retry**, through ddp-sync's existing manual trigger for a whole-session re-import (`POST /trigger/openstates-scrape/nd` with `sessions=` set to session 69 in the form the scheduled run uses, and `full=true`; ddp-sync primitives, "SYNC-181, a whole-session re-import"). No hand-launched task: you cannot launch Fargate and that path takes no lock. If the go says "let Sunday's scheduled run do it" instead, then do nothing here and run Part 3 after that run.
5. **Part 3 (read-only, after the run):** report the run's start and end, the `openstates_pipeline` done line, the `scraper image:` line, and the AFTER numbers from the same queries; then do the checks in "What I check afterwards" by pasting the query output.

## Who builds the image
**Building and registering the new image is Ramon's own command** (`bash deploy-scrapers-image.sh` on the Mac, as himself; RUNBOOK "Deploying a Fargate image change"). The script clones `main` at build start, so a build started now carries #524 (and, if merged by then, the D.C. fixes in PR #523). You cannot launch or register the image (ECS is denied to your host), and I am not asking you to. After Ramon builds, the PM posts a note naming the tag and revision; Part 0 above is how you prove it carries #524. Until that exists, do nothing past Part 1.

## What it does and why
North Dakota's legislature sometimes votes again after a conference report or a concurrence. Its website shows that last vote only as a line in the bill's action list (for example "Second reading, failed to pass, yeas 5 nays 39", with a journal page link); it publishes no roll call for it. Our scraper stored only roll calls, so the EARLIER vote stayed the chamber's counted passage vote. 14 bill-chambers are affected (HB 1013 Senate, HB 1015 House and Senate, HB 1053 Senate, HB 1139 Senate, HB 1020 Senate, HB 1369 Senate, HB 1377 House and Senate, HB 1440 Senate, HB 1448 Senate, SB 2014 House, SB 2201 Senate, SB 2225 Senate). In 12 the later vote also passed (no visible change). In 2 the answer flips: **HB 1377 Senate** (we count passed 46-1; the journal's last vote failed 5-39) and **SB 2225 Senate** (we count passed 35-11; the journal's last vote failed 20-26). PR #524 adds a count-only passage vote (counts and result, no member names, like the 5 veto-override votes of OPEN-901) for each such "Second reading ... yeas N nays M" row on a day the chamber has no roll call. No migration, no setting, no broker change. Tests: 7 new tests on real page cuts, mutation-checked; the full suite has the same 47 environment-only failures as before.

## Part 1 baselines: exact read-only SQL (run now and again in Part 3)
```sql
-- N1 the two flips plus the two extra-vote bills: every vote event, session 69
with nd as (select b.id, b.identifier, s.identifier sess from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
  where s.jurisdiction_id like '%/state:nd/%' and s.identifier='69' and b.identifier in ('HB 1377','SB 2225','HB 1118','SB 2201'))
select nd.identifier, o.classification chamber, v.start_date::date vote_date, v.result,
  (select string_agg(c.option||'='||c.value, ' ' order by c.option) from opencivicdata_votecount c where c.vote_event_id=v.id) counts,
  array_to_string(v.motion_classification,',') label, left(v.motion_text,40) motion
from opencivicdata_voteevent v join nd on nd.id=v.bill_id join opencivicdata_organization o on o.id=v.organization_id
order by nd.identifier, o.classification, v.start_date;

-- N2 the 14 bill-chambers: the LAST passage-labelled vote per chamber (this is the one that counts)
with nd as (select b.id, b.identifier from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id
  where s.jurisdiction_id like '%/state:nd/%' and s.identifier='69'
  and b.identifier in ('HB 1013','HB 1015','HB 1053','HB 1139','HB 1020','HB 1369','HB 1377','HB 1440','HB 1448','SB 2014','SB 2201','SB 2225'))
select distinct on (nd.identifier, o.classification) nd.identifier, o.classification chamber, v.start_date::date vote_date, v.result,
  (select string_agg(c.option||'='||c.value, ' ' order by c.option) from opencivicdata_votecount c where c.vote_event_id=v.id) counts
from opencivicdata_voteevent v join nd on nd.id=v.bill_id join opencivicdata_organization o on o.id=v.organization_id
where 'passage' = any(v.motion_classification)
order by nd.identifier, o.classification, v.start_date desc;
```
**BEFORE, N1, read on the Mac replica 2026-12-10 (only N1 was run by me):**

| bill | chamber | date | result | counts |
|---|---|---|---|---|
| HB 1118 | lower | 2025-03-18 | pass | yes 92, no 1, other 1 |
| HB 1118 | upper | 2025-03-10 | pass | yes 45, no 0, other 2 |
| HB 1377 | lower | 2025-01-23 | pass | yes 91, no 0, other 3 |
| HB 1377 | upper | 2025-04-23 | pass | yes 46, no 1 (the counted vote today) |
| SB 2201 | upper | 2025-01-27 | pass | yes 47, no 0 (no House vote stored at all) |
| SB 2225 | lower | 2025-04-21 | pass | yes 65, no 28, other 1 |
| SB 2225 | upper | 2025-02-04 | pass | yes 37, no 9, other 1 |
| SB 2225 | upper | 2025-05-01 | pass | yes 35, no 11, other 1 (the counted vote today) |

**EXPECTED AFTER (N1):** HB 1377 upper gains a last vote **failed 5-39**; SB 2225 upper gains a last vote **failed 20-26**; HB 1118 lower gains one count-only vote dated 02/05 (earlier than 03-18, so it does not change what counts); SB 2201 lower gains one count-only vote dated 02/11 (the House's only vote on it). Nothing else changes. Expected AFTER (N2), the last passage vote per chamber from the journal: HB 1013 Sen 46-0 pass; HB 1015 House 76-9 and Sen 40-6 pass; HB 1053 Sen 45-2; HB 1139 Sen 47-0; HB 1020 Sen 45-0; HB 1369 Sen 44-2; HB 1377 House 64-25 pass and Sen 5-39 FAIL; HB 1440 Sen 39-8; HB 1448 Sen 47-0; SB 2014 House 74-15; SB 2201 Sen 47-0; SB 2225 Sen 20-26 FAIL (all 2025 regular, mostly 05-02).

## Stop rule
Stop at the first sign of a challenge: a challenge page, a 403 or a 429 from ndlegis.gov in the run's log. Do not retry, do not start another run; report what you saw. Also stop on any load error, a session other than 69, or anything else running when the go is given.

## Not authorized (even on a go)
No other state. No recompute. No relabel. No manifest change and no setting change. No restart. No re-import of any other North Dakota session (64-68 stay as they are). No retry loop and no second run. No hand-launched Fargate task. No scrape, load or archive from the Mac.

## What I check on the Mac side afterwards
1. The 14 bill-chambers end on the journal's last tally (N2 equals the expected line above), HB 1377 Senate failed 5-39 and SB 2225 Senate failed 20-26.
2. A repeat import adds no duplicates: vote-event count for session 69 is the same after a second load of the same data (I will ask for the count before and after, from you, only if Ramon wants a repeat import).
3. HB 1118 House 02/05 and SB 2201 House 02/11 appear exactly once each.
4. Only session 69 changed; other North Dakota sessions and other states keep their counts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
