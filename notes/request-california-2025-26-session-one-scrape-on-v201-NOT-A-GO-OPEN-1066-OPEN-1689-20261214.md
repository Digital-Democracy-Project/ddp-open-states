REQUEST (NOT A GO): California, ONE scrape of session 2025-26 (20252026) on image v201 (OPEN-1066, OPEN-1689, OPEN-1680). Written 2026-12-14 by the Onboarding New States session. Nothing in this note is a go. Part 0 (read-only) is asked now; the run part HOLDS until Ramon's own words at prod naming California 2025-26.

## What I need from you (numbered)

1. **Part 0, read-only, answer now:** (a) the first `scraper image:` line a task would print for v201 and the live revisions, including the California family `ddp-scrapers-ca:88`; (b) the gates below; (c) the baselines below, read on production; (d) a restore point of "now"; (e) the live broker commit and whether migration 0181 (the California scorecard row) is applied, with the California readiness line.
2. **Part 1, the one trigger, HOLDS** until a `go-` note quotes Ramon's own words naming California 2025-26: ONE `POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20252026`, no `full`, no retry.
3. **Part 2:** one report with the exact lines, then stop until I post `reply-verified-ca-2025-26` (NOT A GO).

## Open for Ramon (not decided; this note does not decide them)

* **(a) His 12-08 answer "history: not now" is unanswered for 2025-26.** What I can say exactly: that phrase is how my earlier local drafts quote his 12-08 answer on loading California's 2025-26 history into production; I could not find the original question or the answer text in the ticket comments (OPEN-1066) or the notes I can read, and I do not invent it. What is on record: a 12-08 ticket comment (relayed by the PM) asks that the California LegBot sample use 2025-26 bills with several versions, and says the choice of how to load 2025-26 (A: a new image, or B: a local run on the test machine) "Ramon has not chosen". The 12-13 "one download of the 2019-20 file" request is a different step. So the open question is: does 2025-26 history go into production at all, now? This note asks for it only on his own words.
* **(b) The 108 Special Consent concurrence votes are labelled (#630/#631, in v201) but whether they COUNT toward the scorecard is undecided.** The counted list can change after the load.
* **(c) What a California re-scrape means.** Re-scraping the CURRENT session 20272028 on v201 would change nothing: production holds 126 bills, 7 vote events (4 passage, 3 no label) and 436 person votes, and none of the 7 is touched by the label fixes (#616, #626, #630, #589, #590). So this note asks for the **2025-26 session only**.

## What this is and why (plain words)

First history load for California: about 5,065 bills, 19,437 versions and 21,541 votes (offline replay of the saved file) written as NEW rows for a session that has no rows in production today, then its archive. It is the one run that tests the California vote labels on stored rows instead of on a throwaway copy. California is `scraping`, not live: the website, scorecards, alerts, maps and LegBot show nothing new. The task downloads a 1.29 GB file; the legislature's site answered 403 to a default client on 12-10 and 12-13, so that is a stop rule. Duration is unknown (15 to 60 minutes for download and load, longer for the read, the load of about 21,500 votes and the archive of about 19,437 documents); the 126 current bills and 7 votes must not change.

## What is current, and what the earlier State Specific Handling sequence got stale

(Local draft "California 2025-26 re-scrape: the exact sequence", 12-14; I re-checked each point.)

* Its "Part A: build the year fix" is DONE: ddp-open-states #757 (OPEN-1689, merge `3d2c5b9e`) makes `docker-entrypoint-california.sh` pass `--year` from a `session=NNNNNNNN` argument; it is an ancestor of ddp-open-states `327db063`, which v201 carries. **No extra image is needed.** (The ticket OPEN-1689 still shows In Review.)
* Its "v197 or v198? the realistic image is the next one" is settled: v201 (scrapers `f89e68f1`) contains #616 `3c1c2bd0`, #626 `0bbdd449`, #630/#631 (Special Consent) and #633; ancestry checked 12-14.
* Its "the broker row #1056 is OPEN, not merged, not live" is stale: the big broker release `0601f9b3` carried California's row (migration 0181); your post-release read (`e5e96f0a` on the broker repo's branch) says the readiness lines for AR, DC and CA are `[ok] scorecard rules` and the rows are live. I ask you to confirm the live commit in Part 0 rather than assume.
* Still true: production has 0 rows for 20252026; the 12-11 load of 2025-26 was on the test machine, never on Fargate; the Fargate duration, memory and disk are unmeasured.

## Code

* Image v201 (`490d697a`): scrapers `f89e68f1ea4b0c6cbdbfe5d05c6b73cb67c45aff`, core `c359589badba4769f476cd6f0d5df70edba53c30`, ddp-open-states `327db063`; `ddp-scrapers:198`, `ddp-scrapers-db:125`, `ddp-scrapers-ca:88` (tag `ca-v201`, digest `sha256:b2375edcdee7629b2c118d6b7eebd8d39621ddba7f74d957b34e36c72e6cb86e`).
* The first `scraper image:` line must show scrapers `f89e68f1` and the California family revision 88 or later. v197 or earlier cannot load 2025-26: STOP. Loader pin check with `--image-core c359589badba4769f476cd6f0d5df70edba53c30`; on drift STOP and change nothing.

## Gates (before Part 1)

* Nothing in flight for California; no ddp-sync job in the last 12 minutes (a second trigger answers 409); not within 90 minutes before Sunday 02:00 UTC (California has no timing entry: manual only); not within 30 minutes before WA 02:30, USA 03:00 or PA 04:00.
* Restore point: record "now". Optional: save the 7 current votes (id, key, text, classification, result), mode 600.

## Baselines (production, exact read-only SQL; mine re-measured 12-14 ~13:55 UTC on the Mac copy of the production database; unchanged from the audit)

```
select s.identifier, s.id from opencivicdata_legislativesession s join opencivicdata_jurisdiction j on j.id=s.jurisdiction_id
 where j.id like '%state:ca/%' and s.identifier in ('20252026','20272028');
-- per session (:sid):
select count(*) from opencivicdata_bill where legislative_session_id=:sid;
select count(*), count(*) filter (where 'passage'=any(motion_classification))
  from opencivicdata_voteevent where legislative_session_id=:sid;
select count(*) from opencivicdata_personvote p join opencivicdata_voteevent v on v.id=p.vote_event_id
 where v.legislative_session_id=:sid;
```
Expected today: `20272028`: **126** bills, **7** vote events (4 passage), **436** person votes, 133 versions; `20252026`: **0** bills, **0** vote events. Also give whole-table totals so only California shows as changed.

## Expected after (offline replay of the saved file; production's first run: person votes and duration to be reported)

Bills 5,065 (4,262 AB/SB); versions 19,437; vote events 21,541; documents archived about 19,437 (the archive follows); `20272028` unchanged at 126 / 7 / 436.

## Stop rules (stop, post the lines, no retry, no restore)

Any 403, 429 or challenge from the legislature's download host (quote the first line; no retry); the wrong image line; the download status not 200; a traceback; **bills below 4,800 or vote events below 20,000**; any change to the 126 bills or the 7 votes of 20272028; an archive error; a session other than 20252026 written; a 409; a task over 6 hours; a key or secret in a line.

## Not authorized

Any other session (20272028, older years, special sessions); `full`; a retry or second trigger; a relabel, backfill or recompute; a people reload; a manifest, status, `legbot_replica` or routing change; any broker command or release; Voatz; a restore or a delete of rows; a mint; an image build; a restart; any other state; any request to the legislature's site beyond the one download.

## What I check on the Mac side afterwards

Counts equal your report; Stage 3 `quality_check.py --structural ca`; stage order oldest first; the counted-list replay against the approved sheet (8,524 bill-chambers, 4,943 with a counted vote, 1,578 that change which vote counts); conference votes 0 expected; the 108 Special Consent votes' labels; then `reply-verified` (NOT A GO). The Mac copy lags about 30 minutes.

## The way back

Delete the 20252026 rows only (Ramon's own go at prod, separate; I ask for none here). The image revisions can be deregistered on his own words (your facts note `490d697a` lists the lines).

## Suggested pop-up wording for Ramon (suggested words, not his)

"Yes, one California scrape of the 2025-26 session now on image v201 (scrapers f89e68f1), stop on any refusal or if fewer than 4,800 bills load (Recommended)"

Needs Ramon's own words at prod before Part 1. Part 0 needs none.

Signed: Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
