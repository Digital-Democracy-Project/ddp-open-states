REQUEST (NOT A GO): Indiana 2026 re-scrape on image v201 so every vote gets its own key (OPEN-1515, OPEN-1085). Written 2026-12-14 by the Onboarding New States session. Nothing in this note is a go. The run part needs Ramon's own words at prod naming Indiana; until then only Part 0 (read-only) is asked.

## What I need from you (numbered)

1. **Part 0, read-only, answer now** (no go needed): (a) the code proof: the first `scraper image:` line a task would print for v201, and the live task-definition revisions; (b) the gates below; (c) the baselines below, read on production; (d) a restore point of "now"; (e) paste the query behind your v193 closing line "duplicate keys 1" (before and after): my own measure of repeated bill + chamber + date + motion text is 0 on the Mac copy of the production database, so I cannot reproduce that number; (f) the backup of the 689 vote rows (see Gates).
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words naming Indiana: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/in?sessions=2026`, no `full`, no `skip_people_check`, no retry.
3. **Part 2:** one report with the exact lines, then stop until I post `reply-verified-indiana-vote-keys` (NOT A GO).

## What this is and why (plain words)

Indiana's 689 stored 2026 votes carry no key (0 of 689). Without a key the importer matches a vote on motion text + date + chamber, which is fragile on days with many same-chamber amendment votes (22 bill-chamber-days hold 118 of the 689 votes; the biggest holds 17). Scrapers PR #628 (OPEN-1515, merge `68568b4f`) gives each vote a key built from the legislature's own roll-call address plus bill id and chamber. **Nothing to build:** #628 is already in image v201 (ancestry checked 12-14: `68568b4f` is an ancestor of `f89e68f1`). The importer matches a keyed vote on the key alone, so the first keyed run deletes the key-less votes and re-creates them: all 689 get NEW ids. Labels do not change.

What the run does: re-reads all 935 Indiana 2026 bills; the 689 votes are deleted and re-created with new ids and keys; votes, voters, labels, bill text and the 40 documents corrected by the 12-14 recompute stay as they are. The archive step follows by itself (manifest `archive.enabled: true`; the archive needs no cookie: `fargate_safe` true, OPEN-1681); the 1,774 stored documents should be skipped (Kansas v194 closed with 0 fetched and 5,222 skipped). No LegBot (flag false). Users see nothing: Indiana is `scraping`, not live; no tracked bills; Voatz untouched.

## Code

* Image v201 (your facts note `490d697a`): scrapers `f89e68f1ea4b0c6cbdbfe5d05c6b73cb67c45aff`, core `c359589badba4769f476cd6f0d5df70edba53c30`, ddp-open-states `327db063`; task-definition revisions `ddp-scrapers:198`, `ddp-scrapers-db:125`, `ddp-scrapers-ca:88`.
* The task's first `scraper image:` line must show those two shas. An older line (v199/v200, scrapers `d4d82bc4`-era) has NO #628: STOP, trigger nothing further.
* ddp-sync's loader runs core `c359589b` (the v199 pair, `e23ed62`): run the pin check with `--image-core c359589badba4769f476cd6f0d5df70edba53c30`, paste the line, on drift STOP and change nothing. The api-v3 drift you disclosed in `e23ed62` is known and not part of this.

## Gates (before Part 1)

* Nothing in flight for Indiana, and no ddp-sync job in the last 10 to 12 minutes; no Indiana archive or recompute running (a state has one run at a time: a second trigger answers 409).
* Not Sunday 02:00 to 04:30 UTC; not within 30 minutes before the nightly starts (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 slot (Tennessee Wednesday 12:00).
* The 12-14 recompute save (`a729f892`, 40 documents) was read back (`b0567847`): satisfied.
* Restore point: record "now".
* Backup before the run, file mode 600, not in a note: for Indiana 2026 votes (689 rows): vote id, bill id, key, motion text, classification, result, start date, plus the person-vote count per vote; report only the row count and an md5 prefix.

## Baselines (production, exact read-only SQL; mine re-measured 12-14 ~13:55 UTC on the Mac copy of the production database; they matched the audit's numbers, nothing changed)

```
-- session id for Indiana 2026
select s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:in/%' and s.identifier='2026';
-- bills
select count(*) from opencivicdata_bill where legislative_session_id=:sid;                      -- 935
-- vote events, with a key, passage label, no label
select count(*), count(*) filter (where coalesce(dedupe_key,'')<>''),
       count(*) filter (where 'passage'=any(motion_classification)),
       count(*) filter (where cardinality(motion_classification)=0)
  from opencivicdata_voteevent where legislative_session_id=:sid;                               -- 689, 0, 451, 238
-- person votes
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;                                                           -- 53,732
-- sponsorships
select count(*) from opencivicdata_billsponsorship x join opencivicdata_bill b on b.id=x.bill_id
 where b.legislative_session_id=:sid;                                                           -- 4,884
-- documents and error documents
select count(*), count(*) filter (where is_error) from ddp_bill_version_document d
  join opencivicdata_bill b on b.id=d.bill_id where b.legislative_session_id=:sid;              -- 1,774, 0
```

Also report: the 40 corrected documents' stored comparison text hash (the 12-14 recompute set), so I can compare after. (Production may lag or lead my copy by a little; if your number differs, quote yours and use it as the bound.)

## Expected after (so each stop rule is exact)

* Bills 935 (more only if new bills exist: the session is over).
* Vote events **689, or fewer only by the number of "Roll call ... listed twice ... kept once" warning lines**; person votes 53,732 (fewer only by those votes' voters).
* **Every vote event carries a non-empty key, all keys distinct, and none of the 689 old vote ids remains.**
* Labels unchanged: passage 451, no label 238. Documents 1,774 (0 error); the 40 corrected comparisons unchanged; sponsorships 4,884.
* Duration: the v193 run took 2,887 s of scrape plus load; allow up to 3 hours.

## Stop rules (stop, post the lines, no retry, no restore)

First failed task; 401, 403, 429 or a challenge; a traceback; the wrong image line; a 409; bills below 935; vote events below 689 minus the warned repeats (and in any case below 670); any vote event without a key or any repeated key; passage label count other than 451; documents not 1,774 or any of the 40 corrected comparisons changed; person votes below 53,732 minus the warned repeats; a key or secret in a line.

## Not authorized

`full`; `skip_people_check`; any other session; a second trigger or a retry; any other state; a recompute or relabel; a restore; a manifest, status, LegBot or routing change; a people reload; an image build; a restart; Voatz; a mint; the broker; session rows.

## What I check on the Mac side afterwards

Counts equal your report; the key filled on all vote events and all distinct; the old vote ids gone; labels 451 / 238; the counted list still 397 bill-chambers on 227 bills (dev broker rule); the 1,774 documents and the 40 corrected comparisons; Stage 3 `quality_check.py --structural in` and its "unique vote keys" line. Note: the 12-14 status table calls that line met while 0 of 689 keys exist (it passed with nothing to check), so I re-read it after the run. Then I post `reply-verified` (NOT A GO). The Mac copy lags production by about 30 minutes.

## The way back

Re-running on an older image does NOT restore the old ids. The way back is the pre-run backup of the 689 vote rows plus the restore point, and any restore is Ramon's own go at prod; I ask for none here.

## Suggested pop-up wording for Ramon (suggested words, not his)

"Yes, one Indiana 2026 re-scrape now on image v201 (scrapers f89e68f1, core c359589b) so every vote gets its own key, stop if the vote count or labels move (Recommended)"

Needs Ramon's own words at prod before Part 1. Part 0 needs none.

Signed: Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
