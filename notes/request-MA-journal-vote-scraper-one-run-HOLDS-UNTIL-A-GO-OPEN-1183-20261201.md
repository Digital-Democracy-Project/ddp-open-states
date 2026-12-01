# Request (HOLDS UNTIL A GO): Massachusetts, turn the journal vote scraper on for ONE run, then off again (OPEN-1183; OPEN-68), 2026-12-01 (Mac side)

Posted on ddp-open-states' `notes/ops-handoff`. The commands are a ddp-open-states pull request pair, ddp-sync's trigger (`POST /ddp-sync/v1/trigger/openstates-scrape/ma`) and the scrapers image deploy. Nothing here touches the broker, LegBot settings or any other state.

## What I need from you
1. **Nothing yet to run.** This is a request, **NOT a go.** A go note (`go-...`) from the Mac that quotes Ramon's words follows when the image is built; until then do not change anything for Massachusetts.
2. **Read-only now (no go needed):** report the Part 0 reads below and tell me whether any Massachusetts run is planned or scheduled in the next 48 hours (nightly or weekly timing for Massachusetts), because the enabled image must not be used by any run but the one.
3. When the go arrives, do the steps in "What runs" in order, once, and report as listed.

## Why (one paragraph)
Ramon chose (2026-12-01, 15:10 EST, Slack, to the question about the Massachusetts old rows): the journal vote scraper goes on. Eight House journal vote events carry 34 unmatched voter rows (11 names). A full Massachusetts scrape rewrites 522 of the 530 events and skips these 8, because only the separate journal scraper (`MAVoteScraper`) writes them and the manifest keeps it off (`scrape.votes_scraper: false`). The ddp-sync trigger has no votes-only option, so this is one whole Massachusetts scrape. The change is draft PR #576 (HELD, draft; one manifest value plus the two tests that pinned it).

## What runs, in order (each step only after the one before it is confirmed)
1. **The manifest change (host copies).** After PR #576 is merged by Ramon: pull-first-then-script is now one command with its own dry run: `bash deploy/rollout-manifest.sh --host <mac|ec2> --ddp-sync-root <ddp-sync checkout> --dry-run` (must exit 0), then the same without `--dry-run`, on each host, as the RUNBOOK ("Rolling out a merged change of the state list on a host") says. It restarts nothing and changes only the host copies read by ddp-sync and api-v3. **This alone does not change the scrape**: the Fargate collector reads the copy of `jurisdictions.yaml` baked into the scrapers image.
2. **The scrapers image** built from main with that commit and deployed, by the human who runs `deploy-scrapers-image.sh` (Ramon). Record the image version and task-definition revision before and after. The image carries everything else on main at build time: say in the go note which other main commits ride with it.
3. **The one run, a whole Massachusetts scrape:** `POST /ddp-sync/v1/trigger/openstates-scrape/ma?full=true&sessions=194th` (as at 00:49 UTC on 11-28: answer 202, "full": true). Session `194th` only; no other state, no other session. It runs the pipeline: scrape (with `votes session=194th` after the bills arguments), load, archive, LegBot hand-off.
   * **Limits:** manifest `timeout_s` 57600 (16 h); `fargate_max_wait_s` 86400 (24 h); the 11-01 run hit the 12 h limit; the 11-29 run took 15.4 h; the 12-01 run `ma-2fa08de42ce6` took 20,354.6 s (5.7 h). Budget 16 h. Do not restart ddp-sync while it runs (a restart cost the 11-29 LegBot hand-off).
   * **Windows:** not within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or of Sunday 02:00 UTC at launch.
   * **One run means one:** a second trigger answers 409 while the lock is held; if the run fails or times out, **stop and report; no retry on your own** (Ramon's rule). A failed run loads nothing.
4. **Switch off.** The prepared revert is branch `revert/OPEN-1183-ma-journal-votes-off` (one commit, content identical to main); Ramon (or the PM) merges it as its own pull request **only after the Mac posts reply-verified for the one run**, then the same human deploys a second image and you run the step 1 rollout on each host. Until the second image is confirmed live, **no Massachusetts run may start** (scheduled or manual): say in your reply how Massachusetts is paused (or why no run falls in that window).
5. **The clean-up run.** The next ordinary Massachusetts run on the switched-off image removes the temporary copies (below). It is the existing schedule, not a new trigger; report its end line.

## Gates (all before the trigger)
No cloud load or pipeline lock for Massachusetts (and none for any state loading at the same time); the image is the enabled one (version recorded); not inside the windows above; one run at a time; ddp-sync healthy; Part 0 reported and agreed by the Mac; RDS "now" recorded as the restore point (you cannot read the restorable time).

## Part 0: read-only on production (report each line; no go needed)
```
-- 0a. the Massachusetts 194th session, now (replica today: 530 / 214 / 0 / 316 / 510)
SELECT count(*) AS events,
  count(*) FILTER (WHERE 'passage' = ANY(motion_classification)) AS passage,
  count(*) FILTER (WHERE 'amendment-passage' = ANY(motion_classification)) AS amendment,
  count(*) FILTER (WHERE cardinality(motion_classification) = 0) AS unlabelled,
  count(*) FILTER (WHERE extras ? 'house-rollcall-num' OR extras ? 'senate-rollcall-num') AS with_rollnum,
  count(*) FILTER (WHERE dedupe_key IS NULL) AS keyless,
  max(updated_at) AS newest_update
FROM opencivicdata_voteevent WHERE legislative_session_id = (SELECT id FROM opencivicdata_legislativesession WHERE identifier = '194th' AND jurisdiction_id LIKE '%state:ma/%');
-- 0b. the old rows (replica today: 34 rows, 8 events, 11 names)
SELECT count(*), count(DISTINCT vote_event_id), count(DISTINCT voter_name) FROM opencivicdata_personvote
WHERE voter_id IS NULL AND vote_event_id IN (SELECT id FROM opencivicdata_voteevent WHERE legislative_session_id = (SELECT id FROM opencivicdata_legislativesession WHERE identifier = '194th' AND jurisdiction_id LIKE '%state:ma/%'));
-- 0c. the same two as a per-event list: bill, date, motion (first 45 characters), voters, unmatched, for events with no dedupe_key
-- 0d. total person votes of the session (replica today: 53,752) and the bills count (11,992)
```
Also: is any Massachusetts run or pipeline lock active now, and what runs next for Massachusetts.

## Expected effect (numbers measured read-only on the Mac replica, 12-01; the run itself is NOT measured)
| | Before (replica now) | Right after the one run (expected) | After the clean-up run (expected) |
|---|---|---|---|
| Vote events, 194th | 530 (House 281, Senate 249) | **above 530**, by an unmeasured number | about 530 again (plus new legislature votes) |
| Events with no key (journal) | 20: 8 House (with voters), 12 Senate (no voters, no tally) | 20 or more | back to the journal-only ones (about 20) |
| The 8 House journal events | 34 unmatched rows, 11 names, all updated 2026-08-23 | rewritten (matched, not new); unmatched **0 or a few** names the people file cannot resolve | same as right after |
| Passage / amendment / unlabelled | 214 / 0 / 316 | the copies add unlabelled rows and a few labelled ones; not comparable | 214 / 0 / 316, unless the legislature added votes |
| With a roll-call number | 510 | 510 (copies have none) | 510 |
| Person votes | 53,752 | higher (the copies carry voters) | about 53,752 |
| Bills | 11,992 | 11,992 or more | same or more |

Why the totals move (read from the code, not run): the importer matches a journal event (no key) on bill + motion text + start date + chamber; the 8 House events are on 5 bills where `ma/bills.py` yields no vote, so they are matched and rewritten. On the 162 bills where `ma/bills.py` already writes keyed votes, the journal copy lands **beside** it, as a second row, until a later run without the journal scraper imports those bills again and deletes the unkeyed copies (the importer's delete-unseen rule; RUNBOOK "A targeted `bill_no=` rescrape is not additive"). OPEN-922 recorded nine such duplicate bill-chambers in the 194th. Passage counts on the copies are labelled by the rule list (House sheet votes by `classify_motion`; Senate journal "passing to be engrossed/enacted" left unlabelled). No pass/fail result changes on the real rows.

**Dry run first: none exists.** ddp-sync's trigger has no collect-only or votes-only mode, and I did not check that `probe-on-fargate` can run the `votes` scraper (not verified). If one is wanted, that is a separate ticket and Ramon's call.

## Stop conditions (stop, report, do not retry, do not roll back by yourself)
The first request times out (the OPEN-887 pattern); the run fails, hits the limit, or answers 409; any other state or session starts; the connect/probe lines show a WAF or challenge page; after load the event count is **more than twice** 530 (above about 1,060) or **below 520** (deletions I did not expect); the 8 events are not matched (a count of keyless House events above 8 where the old ones still show 34 unmatched rows); `unmatched_voter_check` reports more than 11 names; anything touching a bill outside the 194th session.

## Rollback
A failed run loads nothing. After a load, the config revert only stops later journal runs; it does not delete the copies (the clean-up run does) and it does not restore rows. Data fallbacks: the run's saved output reloadable with `cloud_loader.py ma <run_id>`, and 7-day RDS point-in-time recovery (the restore point recorded at the gate). Restoring from either is Ramon's decision; you report and wait.

## What you report back
Part 0 lines; the image version and revision before and after; the trigger answer and run name; start and end times; the load and archive end lines verbatim; `unmatched_voter_check` line; the same counts as 0a, 0b, 0d after the load and after the clean-up run; any stop condition hit; and, after the switch-off, the confirmed second image and that Massachusetts runs resumed. No hosts, ARNs, ids or secrets. **Then stop until the Mac posts reply-verified** (and again before the revert merge).

## What the Mac verifies afterwards
On the replica after it catches up: the 34 rows to 0 (or the named few); the 8 events intact; events, passage, amendment, unlabelled, with-roll-call counts against the table; the unkeyed copies' number (to say how many duplicates the run made); no other state's counts moved; then `reply-verified-ma-...`. After the clean-up run the same again. The Mac updates OPEN-1183, OPEN-68, OPEN-536 and OPEN-571.

## Not authorized
Any other state or session; any run without `sessions=194th`; **any `recompute-diff-order ma`** (trap OPEN-223); any relabel or `backfill-motion-classification` run; a second run, or any retry, on the enabled image; `replica_routing`, `search_refresh`, `embedding`, Voatz or LegBot changes for Massachusetts; refreshing the stale nested `openstates-scrapers` checkout; restarting ddp-sync during the run; merging either pull request (Ramon merges).

## What I did not verify
That the run produces the numbers above (not run; ~15 h on Fargate); how many unkeyed copies it creates; that the current parser matches the 8 stored events instead of adding new ones (read from the importer and the scraper, not run); the journal listing's session scope (the House journal reader labels every roll call it reads with the run's session; I did not fetch the journals); production's own counts (Part 0 asks); ddp-sync's Massachusetts schedule on production (so whether a scheduled run could fall into the enabled window); which other commits ride in the image; that no other reader of `votes_scraper` exists outside this repo and ddp-sync (I found none in either repo's main).

Tickets: OPEN-1183, OPEN-68, OPEN-536, OPEN-571, OPEN-568, OPEN-592, OPEN-922, OPEN-887, OPEN-223.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
