REQUEST (NOT A GO): New Jersey, one scrape of session 222 on image v201 so the 29 concurrence votes get their labels (OPEN-1029, OPEN-1696). Written 2026-12-14 by the Onboarding New States session. Nothing in this note is a go. Part 0 (read-only) is asked now; the run part HOLDS until Ramon's own words at prod naming New Jersey.

## What I need from you (numbered)

1. **Part 0, read-only, answer now:** (a) the first `scraper image:` line a task would print for v201 and the live task-definition revisions; (b) the gates below; (c) the baselines below, read on production; (d) a restore point of "now"; (e) what a scheduled New Jersey run would read (there is no timing entry: manual only; confirm).
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words naming New Jersey: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/nj?sessions=222`, no `full`, no `skip_people_check`, no retry.
3. **Part 2:** one report with the exact lines, then stop until I post `reply-verified-nj-session-222` (NOT A GO).

## Why his own words are needed here (the stricter reading)

Your v201 facts note `490d697a` says the New Jersey re-scrape needs Ramon's own words, and his 12-12 words on label re-scrapes were asked state by state. I take that reading. For the record only: HOUSE-RULES line 181 (Ramon 12-10: a normal single scrape needs no go) could be read to cover one trigger on the current session with no `full` on the current image. **That is a NOTE ONLY, not relied on here.**

## What this is and why (plain words)

New Jersey session 222 holds 11,727 bills. Four merged label changes have never touched the stored rows: #599 (OPEN-1637, Assembly "CONCUR IN SA" is passage), #600 (OPEN-1638, same-day order rank), #601 (OPEN-1639, resolutions), all in v193 and later, and #633 (OPEN-1696, merge `f89e68f1`: Senate "CONCUR ASMB AMEND" is passage with its same-day rank), only in v201. Stored today: all 18 "CONCUR IN SA" and all 11 "CONCUR ASMB AMEND" votes have no label (read 12-14). Ramon's words 12-14: "Count it as final passage (Recommended)"; counted list "Approve: 465 now, plus the Senate's 11 once labelled (Recommended)".

The load is an upsert; nothing is deleted. Expected change: the 29 concurrences gain the label passage (18 Assembly, 11 Senate). Users see nothing: New Jersey is `scraping`, not live; no Voatz; no tracked bills; LegBot not involved.

**Session rows:** the broker's session rows 220, 221 and 222 exist (created 12-11), and the three session dates the broker's onboarding dry run said "would update" were proven harmless: they equal the dates in the data service, so the update would rewrite the same values (your note `99b57a54` on the broker repo's branch; 0 bills, 0 tracked, 0 Voatz ids). This note asks nothing about session rows.

**The counted-list wording** "465 now plus the Senate's 11 once labelled" is read AFTER the run, on stored rows: the Senate's 11 may replace a chamber's earlier counted vote, so the bill-chamber count may stay 465. I compute it and show Ramon; the wording is ambiguous until then.

## Code

* Image v201: scrapers `f89e68f1ea4b0c6cbdbfe5d05c6b73cb67c45aff` (contains #633; ancestry checked 12-14), core `c359589badba4769f476cd6f0d5df70edba53c30`, ddp-open-states `327db063`; `ddp-scrapers:198`, `ddp-scrapers-db:125`, `ddp-scrapers-ca:88`.
* The first `scraper image:` line must show scrapers `f89e68f1` or later. v200 or earlier lacks #633: STOP.
* Loader pin check with `--image-core c359589badba4769f476cd6f0d5df70edba53c30`; on drift STOP and change nothing.

## Gates (before Part 1)

* Nothing in flight for New Jersey; no ddp-sync job in the last 12 minutes (a state has one run at a time: a second trigger answers 409).
* Not Sunday 02:00 to 04:30 UTC; not within 30 minutes before the nightly starts (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 slot.
* Restore point: record "now". The 12-11 run took about 35 minutes to its last write.

## Baselines (production, exact read-only SQL; mine re-measured 12-14 ~13:55 UTC on the Mac copy of the production database; unchanged from the audit except the document count, corrected below)

```
-- session id for New Jersey 222
select s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:nj/%' and s.identifier='222';
select count(*) from opencivicdata_bill where legislative_session_id=:sid;                      -- 11,727
select count(*), count(*) filter (where 'passage'=any(motion_classification)),
       count(*) filter (where cardinality(motion_classification)=0),
       count(*) filter (where coalesce(dedupe_key,'')<>'')
  from opencivicdata_voteevent where legislative_session_id=:sid;                               -- 2,057, 482, 59, 2,057
select motion_text, count(*), count(*) filter (where cardinality(motion_classification)=0)
  from opencivicdata_voteevent where legislative_session_id=:sid
   and motion_text in ('CONCUR IN SA','CONCUR ASMB AMEND') group by 1;                          -- 18 / 18 and 11 / 11 unlabelled
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;                                                           -- 46,012
select count(*) from opencivicdata_billsponsorship x join opencivicdata_bill b on b.id=x.bill_id
 where b.legislative_session_id=:sid;                                                           -- 33,205
select count(*) from opencivicdata_billversion x join opencivicdata_bill b on b.id=x.bill_id
 where b.legislative_session_id=:sid;                                                           -- 12,417
select count(*) from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
 where b.legislative_session_id=:sid;                                                           -- 12,432
```

Correction to the audit draft: it quoted "documents 2,540"; I could not reproduce that. The stored document count for session 222 is 12,432 (all archived), so the bound below uses 12,432. Every other session of New Jersey holds 0 bills. Quote your own numbers if they differ and use them as the bounds.

## Expected after

Bills 11,727 or more (new bills since 12-10 are possible); vote events 2,057 or more; person votes 46,012 or more; versions 12,417 or more; documents 12,432 or more; sponsorships 33,205 or more; passage label **482 to 511** (the 29 concurrences gain passage, plus any new votes); no label **59 down to 30**; `failed=0`. Allow 3 hours.

## Stop rules (stop, post the lines, no retry, no restore)

First failed task; 401, 403, 429 or a challenge; a traceback or EmptyScrape; 0 bills; bills below 11,727; vote events below 2,057; person votes below 46,012; passage label count below 482; a session other than 222 written; the wrong image line; a 409; a run over 3 hours, or 4 hours without a log line; a key or secret in a line.

## Not authorized

A timing entry; a second trigger or a retry; `full`; `skip_people_check`; other sessions; a recompute or hand relabel; any other state; LegBot or `legbot_replica`; `status: live` or any switch-on (PR 734 stays held); session rows; Voatz; a broker release; a restart; a pull.

## What I check on the Mac side afterwards

Counts equal your report; the 29 votes labelled; the counted list with the dev broker's rule (465 bill-chambers on 340 bills today) and what the Senate's 11 do to it; the four same-day tie bills (A 3318, A 4015, A 4745, A 5328) order; Stage 3 `quality_check.py --structural nj`; stage order oldest first; then `reply-verified` (NOT A GO). The Mac copy lags about 30 minutes.

## The way back

Loads are upserts. Putting the old labels back needs a run on an older image, only with Ramon's own go at prod; I ask for none here.

## Unclear / not verified

Whether the 12-11 govbot waivers (16 bills, S 5070, 6 vote artifacts) end after a completed scrape plus a govbot re-run: the 12-11 run was already such a scrape, so the waiver status is the ticket's latest line, not this run.

## Suggested pop-up wording for Ramon (suggested words, not his)

"Yes, one New Jersey scrape of session 222 now on image v201 (scrapers f89e68f1) so the 29 concurrence votes get their labels (Recommended)"

Needs Ramon's own words at prod before Part 1. Part 0 needs none.

Signed: Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
