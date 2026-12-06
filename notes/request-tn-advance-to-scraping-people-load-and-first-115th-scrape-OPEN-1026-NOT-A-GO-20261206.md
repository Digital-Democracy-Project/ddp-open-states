# REQUEST (NOT A GO): Tennessee: manifest probing -> scraping, people load, and the first manual scrape of the 115th General Assembly (OPEN-1026, OPEN-1320, OPEN-1326; epic OPEN-146). 2026-12-06 (Mac side, State Specific Handling)

This is a request, not a go. The PM writes each go from Ramon's own words naming Tennessee. Three parts, each its own go; **the only ordering rules are the real ones**: the people load before the scrape (ddp-sync answers 409 for a state with no legislators), the image before the scrape, and the manifest rollout on an empty cluster. Scrapes of other states run in parallel; nothing here waits on another state's run.

## Why (plain words)
Ramon wants states with 2027 pre-filed bills ready for LegBot. Tennessee has about 37 pre-filed bills for the 115th General Assembly (Ramon's relay; not counted by me). Your read of the v113 probe (28fc24d) is YELLOW: gates A to D pass, 21 responses all 200. Tennessee is `probing` with every flag false; no Tennessee data exists in production.

## What I need from you
1. **Part 0, read-only, now:** the baselines below.
2. **Part 1, under a go naming it: the manifest rollout** of PR **#639** (HELD draft; head fills at the go): `advance-jurisdiction tn scraping`: `status` probing -> scraping, `enrollment.people_refresh`, `enrollment.cloud_path` and `archive.enabled` false -> true. **Expected dry-run diff: `jurisdictions.yaml` only, 4 insertions and 4 deletions, only the `tn` block** (status, people_refresh, archive.enabled, cloud_path); validator 46 jurisdictions valid. Stop if any other line, any other state, or `legbot_replica`, `embedding`, `replica_routing`, `diff_cleaner`, `waf` changes. Gates: an empty cluster (no ECS task), not within 10 minutes of Sunday 02:00 UTC, the rollout script's dry run first, restore point recorded, drift check after (do not restart anything).
3. **Part 2, under a go naming it: the people load.** The people fork `Digital-Democracy-Project/people` `main` is `a853a8e425` (merge of the latest Tennessee data: `a0948d1b9f`, OPEN-1257, 2026-12-03, which adds House District 84's Szalaj); under `data/tn/`: **132** legislature files (99 House + 33 Senate), **169** retired, **3** executive, **8** municipalities = **312** files for `os-people to-database tn`. `os-people lint tn` exits 0 on that commit (read by me 12-04). Run `os-people to-database tn --safe` first (expected created 312, updated 0, no "went missing"; `--safe` exits 1 on purpose and still writes the municipality jurisdictions: harmless, idempotent), then the real load once; checks after as in the South Dakota request `request-south-dakota-people-load-...-OPEN-987-20261203` (people with an active upper or lower membership today: expect **132**). The state jurisdiction row must exist; if it does not, stop and reply. Stop and reply if `created` differs from 312 by more than a handful, any person is reported updated or missing, or anything touches another state.
4. **Part 3, under a go naming it: the first manual scrape of the 115th**: `POST /ddp-sync/v1/trigger/openstates-scrape/tn?sessions=115` (one code, no arguments; `full=true` is not needed: no watermark, so the first collect is a full read). **Preconditions: Parts 1 and 2 done, and the scrapers image must carry BOTH scrapers #446 (the 115th session row, `active: False`; merge commit `f148ab2b`) and #450 (Tennessee motion rules, OPEN-1326; merge commit the go names; head `6bc6c8c5` reviewed).** Gate A: name the image revision and its scrapers commit, and prove `git merge-base --is-ancestor f148ab2b <scrapers sha>` and the same for #450's merge commit; if either is not an ancestor, stop (without #446 the scraper does not know `115`; without #450 every vote is labelled passage again). The pipeline is the scheduler's own for that session: collect on Fargate, load, the unmatched-voter check, one whole-state archive; LegBot does NOT start (`legbot_replica` false). Expected: a bounded session read (the legislature's pre-filed list; I expect tens of bills, not thousands; I do not know the number: post it).
5. **After Part 3, one report note** `report-tn-first-115th-scrape-<date>.md`: run id, image revision, counts (bills, vote events, documents stored, errors), duration, archive result, the people check outcome, any alert.

## Baselines (Part 0, read-only; post the lines)
```sql
SELECT count(DISTINCT p.id) AS tn_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Tennessee';
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:tn/%' ORDER BY id;
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id WHERE j.id = 'ocd-jurisdiction/country:us/state:tn/government' GROUP BY s.identifier ORDER BY s.identifier;
```
Expected: 0 people, the state jurisdiction row present (or stop), 0 bills in every Tennessee session (the replica holds 0).

## One thing to know before Part 1
Once Tennessee is `scraping`, ddp-sync gives it the default weekly job (Sunday 02:00 UTC) which reads the ACTIVE sessions (114 and 114S1), not 115 (`active: False`, flipped later). That run is a plain scrape and load of the 2026 sessions with no LegBot (flag false): it uses no MLX time. If Ramon prefers it not to run before the 115th is read, say so and I will ask for a timing entry instead; I am not asking for one now.

## Not authorized
A scrape before Parts 1 and 2; `?skip_people_check=true`; any other state; `legbot_replica`, `embedding`, `replica_routing`, search refresh, session rows, a restart or rebuild beyond what Ramon's own go names; `backfill-motion-classification.py` for Tennessee (never); any recompute.

## What I check on the Mac side afterwards
Tennessee's people on the Mac api-v3 (expect about 132 current), Stage 3 (`quality_check.py --structural tn --api-url`), the govbot check, bill stages, text checks over every comparison, the vote labels (the passage/committee counts against the v113 read), then the sample LegBot run in dev, scorecard rules, session rows, readiness and outlines requests, and the routing and LegBot flags.
Tickets: OPEN-1026, OPEN-1320, OPEN-1326.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
