# REQUEST (NOT A GO; Part 0 and Part 1 only read, Part 2 HOLDS for the owner's own go naming Louisiana and this scrape): Louisiana ONE full re-read of session 2026 on scraper image v170, then a read-back of the counted-vote list. OPEN-480, OPEN-1508, OPEN-1510. 2026-12-10, Votebot Upgrades session

**NOT A GO.** This note states no go and quotes none. Part 2 (the scrape) needs the owner's own go, in the prod session, naming Louisiana and this one scrape. Parts 0, 1 and 3 only read. Part 4 is about a separate step that is NOT asked for here.

## What I need from you
1. **Part 0 (read-only, now):** the gates below. Paste the lines (image revision, nothing running for Louisiana, the timing you read, the restore point).
2. **Part 1 (read-only, now):** run the BEFORE SQL on the production database and paste the numbers and the five bills' stored rows. Mine are below; yours win, a difference is a finding.
3. **Part 2 (HOLDS for a go note quoting the owner's own words):** ONE `POST`, no retry, in a window you name that does not collide (Part 0, gate 5). Then status notes at the hour marks and one report.
4. **Part 3 (read-only, after the run):** run the same SQL again and paste the AFTER numbers; then stop and wait for my `reply-verified-la-rescrape`.
5. Do not start a broker recompute, a relabel, a manifest change, a restart or anything in the "Not authorized" list.

## Why (plain words)
Louisiana's list of votes that count on a legislator's scorecard is waiting for the owner's approval (OPEN-480, line 19). Reading it against the legislature's own record found three things in the stored data, and the scraper now fixes all three, but only a new read of Louisiana's session puts the fix into the stored rows:
* **SB 243 and SB 317 (Senate)** passed the Senate (31-0 on 03-18 and 37-0 on 03-24) but their votes are stored with the author's name instead of "FINAL PASSAGE", so they carry no passage label and count for nothing. Fix: openstates-scrapers #534 (OPEN-1508), now labelled passage.
* **HB 527 (#283), HB 646 (#1133), SB 123 (#1582), all House:** the legislature recorded them as FAILED for lack of two-thirds of the members elected (70 yes needed; 68, 62 and 63 yes), but they are stored as passed. Fix: #536 (OPEN-1510), the stored result now follows the legislature's recorded verdict.
The last Louisiana run (12-10 12:00 UTC, `la-bd290caf81b4`, report `c489811`, on v167) changed nothing, as expected: v167 has neither fix. **A one-time full re-read (`full=true`) is needed because an unchanged bill is not imported again.** The owner decided two list rules earlier today (a failed compromise vote does not replace the earlier passage vote; resolutions count); neither is in this scrape (see Part 4).

## The code
* **Image v170:** `ddp-scrapers:167` / `ddp-scrapers-db:94` / `ddp-scrapers-ca:57`, as the PM's note `286baa11` gives it (digest `sha256:53d2946612d7ab9a5465c1cb84786e493f7b54d854293015b9743ed9c28bd49d`; scrapers main `5fa7262a`, which carries #534, #536 and #535; core `62698277e11350cd9cd820c8cc1ed4d06f0aab7c`). Your host cannot read ECS: quote the PM's note and read the first log line of the run's task.
* **Ancestry proven on my side** (`git merge-base --is-ancestor`, in the scrapers fork): #534's merge `7036b067` and #536's merge `5fa7262a` are both ancestors of `5fa7262a` (which is the image's scrapers commit).
* **STOP CONDITION (image):** the run's first line `scraper image: scrapers=<sha> core=<sha>` must show scrapers `5fa7262a...` (or a later commit that contains it) and core `62698277...` (or later). **If it shows anything older (v167 is `5defdd22`), stop at once, report, and do not retry.** Since the launch is one POST, "before launching" means: prove the newest active revision from the PM's note in Part 0, and check the task's own first line right after the trigger.
* **ddp-sync and the manifest need no change.** Louisiana is `live`, `replica_routing` and `legbot_replica` on, `waf.profile: none`, scrape limit 21,600 s (6 h), archive limit 14,400 s (4 h).

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/la?full=true&sessions=2026`

Where the form comes from: the same call shape as the North Dakota re-read (go `3ae89fd`, run `nd-a05acebc58d7`: `?full=true&sessions=69`) and the Wisconsin go (`e838cef`: `?sessions=` as a comma-separated list). Louisiana's only session with bills is `2026` (2,616 bills; `2027` has 0 and no special session has any), and the manifest's `session_arg` is null, so `sessions=2026` names it. **No `skip_people_check`, no `bill_no`, no other argument, no retry.**

## Part 0: gates (prove each; stop if any fails)
1. **Image:** the newest ACTIVE `ddp-scrapers` revision is the PM's v170 (`ddp-scrapers:167`), per `286baa11`; quote it. Plus the task's first line after the trigger (stop condition above).
2. **Nothing in flight for Louisiana:** no run or archive running (a 409 from the trigger means one holds the lock: stop and report). Other states' runs do not block it (one run per state; Fargate runs in parallel).
3. **No ddp-sync restart planned** in the 6 hours after the start (a restart marks the in-flight run orphaned and resumes it).
4. **Read ddp-sync's live schedule for `la` and say what it shows.** On main, `la` is `weekly, thursday, 12:00` and the run of 12-10 started at that slot by itself. Louisiana is also allowed to go nightly by the automatic cadence escalation (your notes `7dfa4bf`, `320bf45`; `scrape.cadence_escalation` is true for Louisiana); the review job runs at 00:30 UTC. Say whether Louisiana is weekly or nightly right now and at what time it starts.
5. **Name the window.** The last full Louisiana run took 3 h 47 min to collect and about 4 h 02 min start to finish with the archive (`c489811`). Suggested: a weekday START between 17:00 and 19:00 UTC (it ends well before the nightly starts at 02:00 to 04:00 UTC), and never between 11:30 and 16:30 UTC on a Thursday (Louisiana's own weekly run; a manual trigger against it answers 409) nor within 30 minutes before Louisiana's own scheduled start if you read it as nightly. Not Sunday from 02:00. Your window wins; name it.
6. **Restore point recorded:** "now" in UTC (your host cannot read the latest restorable time). Louisiana's load is an upsert; there is no data rollback except the restore point.
7. **Baselines taken first** (Part 1) and posted before the trigger.

## Part 1: BEFORE numbers (read-only SQL on the production database; mine are from the Mac-side copy, newest Louisiana vote update on it 2026-12-01 04:19 UTC, and your 12-10 read says the two agree on 2,616 bills and 3,172 vote events)
**The list rule these queries apply** (the rule as I built the list, from `la-counted-votes-20261210`): per bill and chamber, the most recent vote the scraper labels `passage` (later day wins; same day, the higher roll-call number) is the counted vote, passed or failed; **except** a FAILED vote whose motion text starts with CONCUR or ADOPT, which is set aside and never replaces the earlier passage vote (the owner's 12-10 rule). Only session `2026` is in the list.

**1a. The list totals.** Expect: TOTAL 2,451 counted / 2,432 passed / 19 failed; lower (House) 1,264 / 1,248 / 16; upper (Senate) 1,187 / 1,184 / 3.
```sql
with pv as (
  select b.id as bill_id, b.identifier as bill, o.classification as chamber, ve.start_date, ve.result, ve.motion_text,
         coalesce(nullif(ve.extras->>'house-rollcall-num','')::int, nullif(ve.extras->>'senate-rollcall-num','')::int, 0) as rc
  from opencivicdata_voteevent ve
  join opencivicdata_legislativesession s on s.id = ve.legislative_session_id
  join opencivicdata_bill b on b.id = ve.bill_id
  join opencivicdata_organization o on o.id = ve.organization_id
  where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:la/government'
    and s.identifier = '2026'
    and 'passage' = any (ve.motion_classification)
    and not (ve.result = 'fail' and ve.motion_text ~ '^(CONCUR|ADOPT)')
), last as (
  select distinct on (bill_id, chamber) * from pv order by bill_id, chamber, start_date desc, rc desc
)
select coalesce(chamber,'TOTAL') as chamber, count(*) counted,
       count(*) filter (where result='pass') passed, count(*) filter (where result='fail') failed
from last group by rollup (chamber) order by 1;
```
I ran this exact query once on the Mac-side copy: it returned TOTAL 2451 / 2432 / 19, lower 1264 / 1248 / 16, upper 1187 / 1184 / 3.

**1b. The five bills as stored now.** Expect exactly these five rows (before):
```sql
select b.identifier, o.classification, ve.start_date, ve.result, ve.motion_text, ve.motion_classification
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id = ve.legislative_session_id
join opencivicdata_bill b on b.id = ve.bill_id join opencivicdata_organization o on o.id = ve.organization_id
where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:la/government' and s.identifier = '2026'
  and ((b.identifier in ('SB 243','SB 317') and o.classification = 'upper')
    or (b.identifier in ('HB 527','HB 646','SB 123') and o.classification = 'lower'))
order by b.identifier, ve.start_date;
```
| bill | chamber | date | result | motion text | label |
|---|---|---|---|---|---|
| HB 527 | lower | 2026-04-01 | pass | FINAL PASSAGE (#283) | {passage} |
| HB 646 | lower | 2026-05-11 | pass | FINAL PASSAGE (#1133) | {passage} |
| SB 123 | lower | 2026-05-27 | pass | FINAL PASSAGE (#1582) | {passage} |
| SB 243 | upper | 2026-03-18 | pass | SB 243 BY KLEINPETER (#67) | {} (empty) |
| SB 317 | upper | 2026-03-24 | pass | SB 317 BY REESE (#146) | {} (empty) |

**1c. Whole-state totals.** Expect Louisiana session `2026`: bills 2,616; vote events 3,172; `2027` and `2025s1` 0.
```sql
select s.identifier, count(distinct b.id) bills, count(ve.id) vote_events
from opencivicdata_legislativesession s
left join opencivicdata_bill b on b.legislative_session_id = s.id
left join opencivicdata_voteevent ve on ve.bill_id = b.id
where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:la/government' group by 1 order by 1;
```
**1d. Other states, before:** vote events per state, to compare after (other states move only from their own scheduled runs; say which ones ran).
```sql
select s.jurisdiction_id, count(*) from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id = ve.legislative_session_id group by 1 order by 1;
```
**1e. The 3 compromise cases are already settled by the list rule (not by this scrape):** SB 208 House counts FINAL PASSAGE #1408 (05-19, 97-0), SB 208 Senate counts FINAL PASSAGE #144 (03-24, 37-0), SB 78 Senate counts FINAL PASSAGE #210 (03-31, 37-0). Their failed votes (#1795, #1653, #1570) stay stored and stay failed; this scrape does not change them.

## Part 2: the scrape (HOLDS for a go note quoting the owner's own words)
Do nothing in Part 2 until a `go-` note quotes the owner's real words naming Louisiana and this one scrape. Then: the image check, the gates, the baselines, then the ONE trigger above. Report the run id, the time, and the task's first `scraper image:` line as soon as it starts.
* **Expected size and time:** about 4 hours start to finish (collection about 3 h 47 min at the last full walk, load a few minutes, archive about 2 minutes when nothing changed), inside the 6 h and 4 h limits. A re-read this large is not new: 12-10's run walked 5,792 items in full mode.
* **Stop rules (no retry, ever):** any 401, 403, 429 or challenge from the legislature's site (house rule 8: human pace, never retried); a 409 at the trigger; a traceback or load error; the pipeline ending with `failed` above 0; fewer than 2,616 bills or fewer than 3,172 vote events afterwards; the task's image line older than the stop condition. **Do not restart ddp-sync while it runs.** Status notes at 2 h and 4 h, then one report.
* **What runs after the scrape (read from ddp-sync main; confirm on your host):** the load, the unmatched-voter check, then the archive and its hooks. **LegBot must NOT start:** the archive hook acts only on a 2027 session, and Louisiana has no 2027 bills, so expect `archiver_triggered_legbot_no_sessions_touched`; **if any LegBot job starts, stop and report at once.** Louisiana's search refresh and embedding settings are on: report their lines (`bill_search_refresh_run`, `knowledge_base_embedding_run`; the 12-10 run showed 0 and 0). The broker bill-event signal is off for Louisiana; report whether anything posts to the broker (none should).
* Voatz stays off.

## Part 3: AFTER numbers (read-only, after the run; paste them)
Run 1a to 1e again. **Expected under the list rule: TOTAL 2,453 counted / 2,431 passed / 22 failed** (House 1,264 / 1,245 / 19, Senate 1,189 / 1,186 / 3).
* **SB 243 Senate and SB 317 Senate:** now labelled `{passage}`, result pass, so they are two new counted passes (+2 counted, +2 passed).
* **HB 527 (#283), HB 646 (#1133), SB 123 (#1582), House:** result now `fail` (68, 62 and 63 yes, under the 70 needed); they stay counted, so 3 move from passed to failed.
* Arithmetic: 2,432 passed + 2 - 3 = 2,431; 19 failed + 3 = 22; 2,451 + 2 = 2,453.
* Bills 2,616, vote events 3,172 (no new or lost vote), `2027` still 0. Nothing else in Louisiana changes in the list: **any counted row other than these five that differs after is a finding; report it, do not fix it.** Other states' totals unchanged except by their own runs. Report documents archived and duration.

## Part 4: the broker side (a SEPARATE step, NOT asked for here)
The broker keeps its own counted flag (`eligible_for_scorecard`), and re-evaluating it for Louisiana (`backfill_eligible_for_scorecard`) is a production write that needs **its own go and its own request, later**. It must come AFTER the release that carries the broker's new Louisiana rule, or the broker will differ from the list.
* **Why:** the owner's rule that a FAILED conference-report, concurrence or ADOPT vote does not replace the earlier passage vote is not in the broker's Louisiana config (migration 0105 has no rule rows). BROKER-763 adds it as one new migration (`0164`, a "failed-vote" rule with a pattern like `^(CONCUR|ADOPT)`). **Its PR (ddp-broker-py #1003) was merged 2026-12-10 18:38 UTC (merge `cd96c14c`); I read the broker's `notes/ops-handoff` at about 19:00 UTC and found no release or request that carries it, so it is merged and NOT released.** A release is its own request, not this one.
* **What goes wrong if the recompute runs first:** the broker would count the failed conference votes on SB 208 House (#1795), SB 208 Senate (#1653) and SB 78 Senate (#1570) instead of the earlier passage votes: **failed 25 / passed 2,428 instead of failed 22 / passed 2,431** (still 2,453 counted).
* **Order, for the record:** (1) this scrape and its read-back; (2) the broker release that includes `0164`, its own request; (3) the Louisiana recompute, its own request and go. **Not asked of you now.**
* **What I ask of you today about it (read-only, optional, one line each if cheap):** the broker's latest applied migration number, and how many Louisiana motions the broker holds (it held 0 on 12-01).

## Not authorized
Any other state; any scrape other than the one Louisiana call above (no second run, no retry, no `skip_people_check`, no `bill_no`); a broker recompute, `backfill_eligible_for_scorecard`, a relabel, a `recompute-diff-order`; a broker release; a manifest or timing change; a ddp-sync restart; an image build or registration change; a people load; a LegBot run; anything touching Voatz; editing the list's approval line (that is the owner's, on the ticket).

## What I check on the Mac side afterwards
* The AFTER numbers above from the Mac-side copy once it has caught up (it lags production by hours; I say so if I cannot read the new rows), and the five named bills' rows.
* Louisiana still 2,616 bills and 3,172 vote events; other states unchanged except their own scheduled runs.
* No LegBot job was triggered (LegBot acts on 2027 sessions only; Louisiana has none).
* Then I post `reply-verified-la-rescrape`. I do not record any approval of the list: that is the owner's, on OPEN-480 line 19.

Votebot Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
