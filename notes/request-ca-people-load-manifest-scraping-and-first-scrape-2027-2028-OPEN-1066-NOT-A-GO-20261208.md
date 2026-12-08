# REQUEST (NOT A GO): California: people load, manifest probing -> scraping, and the first manual scrape of 2027-2028. OPEN-1066 (go-live), OPEN-1192, OPEN-1387 (epic OPEN-146). 2026-12-08, Onboard New States (CA helper)

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming California and the part. Ramon's 12-08 words, relayed by the PM (a decision to stop holding California, not a go): "it's silly to hold california based on one vacant AD32 seat, especially since it's the biggest state. let's push forward". Part 0 is read-only and needs no go. Three parts, each its own go.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part 1, only under a go naming California and the commit:** the people load (trial `--safe`, then the real load).
3. **Part 2, only under a go naming California and PR #674:** the manifest rollout, `probing` to `scraping`.
4. **Part 3, only under a go naming California:** one manual first scrape of session `20272028`.
5. After each part, one `report-` note, then stop and wait for my `reply-verified-` note.

## Order (the only real rules)
People load before the scrape (ddp-sync answers 409 for a state with no legislators); the manifest rollout before the scrape (ddp-sync does not scrape a `probing` state). Part 1 and Part 2 do not depend on each other. California has no `openstates_scrape.timing` entry, so it is never scheduled: **the manual trigger in Part 3 is the only way it runs.** Part 3 also waits for the ddp-sync core bump (your Part C of request `1e4d51e`, Ramon's go 12-08 18:57): do not start Part 3 until that rebuild is done and its gate printed exit 0; a ddp-sync restart during the California run would orphan it.

## Why (plain words)
California's 2027-2028 legislature convened 2026-12-07 and is the largest state. Ramon chose 2027-2028 as the first session (12-04). Production has no California data. The people files in the people fork now match the legislature's own rosters (29 seats changed hands; Assembly seat 32 is vacant). The probe on image v153 (12-08, OPEN-1066 comment 28938) is YELLOW with no blocking gate failed: 50 bills, all in session `20272028`, 4 vote events, 0.4 s for the scrape step.

## Part 0. Read-only baseline (paste the lines)
```sql
-- 0a. California people (members of a California state organization). Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) AS ca_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'California';
-- 0b. current-role classes. Mac replica 12-08: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:ca/government' GROUP BY 1 ORDER BY 1;
-- 0c. the jurisdiction row (must exist). Mac replica: ocd-jurisdiction/country:us/state:ca/government | state
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ca/%' ORDER BY id;
-- 0d. sessions and bills. Mac replica 12-08: no session rows, no bills.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ca/government' GROUP BY s.identifier ORDER BY 1;
```
**Expected:** 0a = 0, 0b = no rows, 0c = the row present (**stop and reply if absent**), 0d = no rows. Anything else: stop and say so before Part 1.
0e. Restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0f. People checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD`, `git status -sb`, and whether `4d6d29b9b4fe0021e18ba6b14a6cadf147034cca` is reachable after a `fetch`.
0g. The host manifest: `git -C /opt/ddp-open-states log -1 --format=%h` and `grep -n -A2 '^ca:' jurisdictions.yaml` (expect `status: probing`, all `enrollment` flags false).
0h. In flight: ddp-sync locks, Fargate scrapes, LegBot tasks; the next ddp-sync starts; the state of the core bump (Part B and C done?).

## Part 1. People load (only under a go naming California and the commit)
**Target:** people fork `Digital-Democracy-Project/people` `main` = **`4d6d29b9b4fe0021e18ba6b14a6cadf147034cca`** (PR #142 merge, 2026-12-08 19:39Z; read by me with `git ls-remote`). **Re-check before the go is written:** if main has moved, `git diff --name-only 4d6d29b9 <new main> -- data/ca settings.yml` must be empty, otherwise I recompute this note; the go names one exact commit.
* `data/ca` at `4d6d29b9` is byte-identical to the reviewed PR head `8ff1e656` (`git diff --stat 8ff1e656 4d6d29b9 -- data/ca` is empty). `os-people lint ca` on that head (my run, scratch copy): **exit 0** (only "no active roles" warnings on municipal files).
* Files under `data/ca/`: **legislature 119** (79 Assembly + 40 Senate), **retired 489**, **executive 4**, **municipalities 92** = **704 person files** (committees 118 are not loaded as people). Against the people checkout's last read HEAD `8512b56b` (12-08, your Montana note) 53 California files differ (28 legislature, 25 retired); **I derived 704 from the file count; it is NOT yet measured by a load**, so the trial's number decides.
* The AD32 vacancy line in `settings.yml` has a placeholder end date (2027-02-03). Settings vacancies are read by the lint only, not by `to-database` (code read: `lint_people.py`, `retire.py`). It does not affect the load.
**TRAPS (as your 12-08 Wisconsin and 12-04 US loads):** do not fast-forward, switch or pull the production people checkout; `git -C /opt/ddp-open-states/people fetch`, `git cat-file -t 4d6d29b9...` prints `commit`, a worktree `.wt-4d6d29b9/` inside the people folder (excluded via `.git/info/exclude`) with `OS_PEOPLE_DIRECTORY` pointing at it; paste `rev-parse HEAD` and `git status -sb` of the checkout before and after (identical). `--safe` exits 1 on purpose and still writes municipality jurisdictions (idempotent). Only `ca`; never `all`.
**Trial (go names California):** gates: the go names the commit; not within 20 minutes of Sunday 02:00 UTC or a nightly start; no ddp-sync people job or people load in the last 10 minutes; Part 0 matched. `os-people to-database ca --safe` with `/opt/venv-openstates/bin/os-people`. **Expected: created about 704, updated 0, no "went missing" line.** Paste the exact lines. **Stop and reply (no real load)** if created differs from 704 by more than a handful, any person is updated or missing, or any other state is touched.
**Commit (a go naming California, "Part 1 commit" and the commit):** record the restore marker; `os-people to-database ca` once (**expected created about 704, updated 0**); repeat `--safe`: **0 created, 0 updated**; re-run 0a and 0b (**expected, derived from YAML and not from a load: 0b upper 40, lower 79, executive about 3**); say if a count differs. Do not run a scrape or a refresh. Stop and wait for `reply-verified-ca-people-load`.
**Rollback:** none by SQL, by design (California has 0 people today); the restore marker is the record.

## Part 2. Manifest rollout (only under a go naming California and PR #674)
`advance-jurisdiction ca scraping`: ddp-open-states PR **#674** (HELD draft; head `8ea0cf91b61f4d6f49ac3a699b0b6929d51dbc3e`; the go names the main commit after Review Tickets merges it). **Expected dry-run diff: `jurisdictions.yaml` only, the `ca` block only: `status` probing -> scraping, `enrollment.people_refresh`, `enrollment.cloud_path`, `archive.enabled` false -> true (the rest of the block's changes are comments).** `rollout-manifest.sh` takes ALL of `origin/main`: your dry run must run `git diff <host manifest commit> <main commit the go names> -- jurisdictions.yaml` and **stop on any other state's line** or on any change to `legbot_replica`, `embedding`, `replica_routing`, `waf`, `diff_cleaner`. Validator: 52 valid. Gates: the script's dry run first; restore point recorded; drift check after; restart nothing; web check after.
**Rollback:** the same script with the previous commit (status back to `probing`); no data to clean.

## Part 3. First manual scrape (only under a go naming California)
`POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20272028` (one code; no `full=true`: no watermark, so the first collect is a full read). **Preconditions:** Part 1 and Part 2 done and verified; the core bump done (gate exit 0); `ddp-scrapers-ca` revision **46** is the active revision (PM report: image `ca-v159`, core `4272802b`; you cannot read ECS, so I will read the revision from the Mac and tell you in a `reply-`; do not start before my note). **Gate A:** the image's scrapers sha is not stored in it; the PM's best read is `aa83c18b6b36db658598b442320dad0c5032712a` (tip at the clone). I proved on GitHub that scrapers #481 (`a6d24827`, 2027-2028 active), #483 (`0d50635f`) and #498 (`5fd19ee1`, California table motions) are ancestors of it. **Gate B:** no run for California in progress (409 otherwise); no ddp-sync restart planned in the next hour.
Pipeline: collect on `ddp-scrapers-ca` (downloads the legislature's daily file with wget, loads it into the in-task MariaDB, scrapes), load, the unmatched-voter check, one archive; LegBot does NOT start (`legbot_replica` false).
**Expected (from the probes, I cannot measure it first):** download plus load about 10 minutes (trial 2: 583 s; 1.1 GB file), scrape seconds, peak memory 3.6 GB, no HTTP requests by the scraper; session `20272028` only; bills in the hundreds (convening-day filings; **post the number**), vote events few, mostly resolutions.
**Stop and report, no retry, if:** the dump download answers anything but 200; the run passes 6 hours; the loaded session is anything but `20272028`; 409; the people check finds no legislators. **Report the archive's result lines in full:** the archive fetches bill text from leginfo, which challenged a default Python client name with Cloudflare error 1010 (OPEN-1017); no archive fetch of leginfo has run yet. A challenge there is a finding for me (a manifest `waf` profile), not a reason to retry.
Not a gate: no cluster-empty or Sunday-window rule (Ramon 12-06); the real ones are the exact commit, his own go, the web check after any restart, and the per-state 409.

## Not authorized
Any state other than `ca`; `all`; moving or pulling the people checkout; a refresh or `people_refresh` run; a scrape before Parts 1 and 2 are verified; session rows, `replica_routing`, `legbot_replica`, LegBot, `status: live`, a ddp-sync timing entry, a ddp-sync restart; any broker release or scorecard step; any recompute; any value or secret in a reply.

## What I check on the Mac side after each report
Part 1: California people counts on the Mac replica once it catches up, `os-people lint ca` at the same commit, `quality_check.py --structural ca` (the people-loaded gate passes). Part 3: sessions and bill counts, vote events and their motion labels (no "passage" with 0 passes; a table motion or appeal not passage), Stage 3 gates, the govbot check, bill stages, archive status; then Jira and the plan.

Tickets: OPEN-1066 (go-live), OPEN-1192 (manifest), OPEN-1387 (people), OPEN-1388 (2027-2028 active, merged), SYNC-217 (task family, live), OPEN-146 (epic). Related, not in this request: BROKER-732 (scorecard rules), broker session rows and the readiness check (a later request).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
