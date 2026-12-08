# Request (NOT A GO): South Carolina release in order: image, people load, one rescrape, recompute-diff-order sc (OPEN-976, OPEN-1361, OPEN-1362, OPEN-1363, OPEN-1381, OPEN-1382; Website Upgrades; Ramon: no go given)

Written by Website Upgrades. **Nothing in this note is a go.** Every part below that writes holds until a `go-` note that quotes Ramon's own words and names South Carolina. No other state, no `all`, no Voatz change. Part 0 is read-only and needs no go.

## What I need from you (numbered)
1. **Part 0 (read-only, now):** run the baseline reads below and report the exact lines, plus the current live scrapers revision and image tag as far as your role can read them (if you cannot read ECS say so; I will use the registered-image notes).
2. **Part 1 (needs Ramon's go on the image; not your action):** Ramon builds and registers the new scrapers image himself (`deploy-scrapers-image.sh`, a pushed tag is never reused). Report the new registered revision, db and ca revisions and the core and scrapers SHAs it carries. You cannot launch it.
3. **Part 2 (hold for go): people load for SC**, dry run first, then commit.
4. **Part 3 (hold for go): one bounded SC rescrape** (`full=true`, the 2025-2026 session) on the new image, one run, no retry.
5. **Part 4 (hold for go): `recompute-diff-order sc`**, dry run first (report the exact lines, do not commit), commit under its own go. Stop after it until I post `reply-verified-sc-...`.

## Why (plain words)
South Carolina has been scraping weekly since 12-06 (first scrape: 4,037 bills, 2,053 vote events, 10,491 documents; prod report 5eb9262; status `scraping`, Ramon 12-06 "Keep it at scraping"). It fails Stage 3 and three data rules, and the fixes are merged but not in any image or in the data: (a) 11 legislators' printed names do not match, so 13,289 of 197,766 person votes (6.7%, limit 4.7%) have no person (people PR #140, OPEN-1362); (b) 61.5% of 10,492 versions have no stage (limit 5.5%): core #254 reads the stage from each dated printing's heading, sorts "Filed" last by Ramon's 12-07 decision "Keep it, order it last", and the gate reads the page text (ddp-open-states #656, already merged); (c) the vote labels: 1,759 of 2,053 events read "passage" but only about 380 to 620 are real final votes; Ramon's decisions 12-07: the Senate 2nd Reading counts as passage, concur does not, whole-chamber conference-report adoption counts (scrapers #466, #474, #475).

## The exact code (heads read 12-08 ~05:00 UTC)
* openstates-core `ddp/main` = `1db97f92ab8ea48d35dce6702f41f52e34336c5d` (carries #254, `openstates/ddp_states/sc.py`, `version_stage`, `document_rank`).
* openstates-scrapers `origin/main` = `005e9f77e4055249250e95d0352bdc71e1234452` (carries #466 `790f917a`, #474 `405cfb42`, #475 `a5c3d891`; check each is an ancestor of the image's scrapers commit).
* people fork `ddp/main` = `8512b56b652e80e3052ede4de210eb6bade8f186` (carries #140 `9747b7c8`, 11 `other_names` entries).
* Newest registered image I can read: v151 (ddp-scrapers revision 148, core fec877eb) per `8d61087`; it carries none of the above, so a new image is needed. api-v3 imports core's `version_ordering` (OPEN-538): **api-v3 and ddp-sync must also run a core that carries #254 before the changelogs for SC read the new order**; that rebuild is a separate production step with its own go and is not asked here.

## Part 0: baselines (read-only SQL, run on the production database; report the lines)
```
-- SC documents and versions
select count(*) documents, count(*) filter (where is_bill_version) versions,
       count(*) filter (where is_bill_version is not true) not_a_version,
       count(*) filter (where diff_from_previous_version is null) comparison_null,
       count(*) filter (where diff_from_previous_version = '') comparison_empty,
       count(*) filter (where diff_from_previous_version <> '') comparison_nonempty,
       count(*) filter (where diff_baseline_id is not null) with_baseline
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id like '%/state:sc/%';
-- SC vote events, labels, person votes
select count(*) vote_events, count(*) filter (where 'passage' = any(motion_classification)) passage
from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id
where s.jurisdiction_id like '%/state:sc/%';
select count(*) pv_total, count(*) filter (where pv.voter_id is null) no_person
from opencivicdata_personvote pv join opencivicdata_voteevent ve on ve.id=pv.vote_event_id
join opencivicdata_legislativesession s on s.id=ve.legislative_session_id where s.jurisdiction_id like '%/state:sc/%';
```
Mac replica values for comparison (12-07): vote events 2,053, passage 1,759; person votes 197,766, no person 13,289; versions 10,491 (4,035 Filed + 6,456 dated); the Mac numbers will equal production unless a run happened since.

## Part 2 (holds for go): people load
Load the SC people at people commit `8512b56b` (dry run first: report how many people files change and that exactly the 11 `other_names` additions are new). Gates before the write: the code is what this note says, nothing in flight, no ddp-sync job in the last 10 to 12 minutes, a rollback point (record "now"). After: re-run the person-vote baseline (the relink of the 13,289 existing blank rows is a separate step: `relink-blank-voters sc` dry run first, its own go; the rescrape in Part 3 re-resolves them as it re-imports votes, so read that result first).

## Part 3 (holds for go): one bounded SC rescrape on the new image
One manual trigger (`full=true`, session 2025-2026), once, no retry, stop at the first 403, 429 or challenge. SC has no WAF (profile none). A state has one run at a time: a 409 means a run is going, stop. **Windows to avoid (UTC):** Sunday from 02:00 (SC's own weekly start is Sunday 02:00; the next is 12-13), any nightly state's start in ddp-sync's `openstates_scrape.timing`, and the broker scorecard chain 05:00 to 07:00. The first SC scrape took about as long as the `timeout_s` 21,600 s allows for the scrape and 14,400 s for the archive: read the first run's duration in report 5eb9262 and say if the new run is likely to exceed the 6 h scrape limit. Expected after, from the Mac numbers with the new labels: passage 808 events (621 + 294 Senate 2nd Reading - 107 concur), person votes no-person about 2 (the two glued strings), documents 10,491 plus whatever the legislature added since.

## Part 4 (dry run first; the commit holds for its own go): `recompute-diff-order sc`
Run core at `1db97f92` in a throwaway worktree on `PYTHONPATH` and **prove the rule is present** (`import openstates` prints a path inside the worktree; `git merge-base --is-ancestor 1db97f92 <worktree HEAD>` exits 0; `openstates/ddp_states/sc.py` exists and `document_rank` is importable). Then `recompute-diff-order sc --dry-run` listing into a new empty directory. Expected from my scratch-copy dry run (before the rescrape; the real run's numbers move with the new rows): about 6,138 comparisons corrected, 0 nulled, `is_bill_version` unchanged, no baseline later than its version, of about 3,727 Filed comparisons about 2,210 empty and 1,515 whitespace-only. Report the exact lines and stop. The `--commit` needs its own go note.

## Not authorized
Any other state; `all`; a manifest change, `status`, `replica_routing`, `legbot_replica` or session-row change for SC; a Voatz change; a restart or rebuild of api-v3 or ddp-sync; the broker release (migration 0153, BROKER-669, is a draft and not asked); any relink or backfill not named above; any probe.

## What I check on the Mac side afterwards
`quality_check.py --structural sc` (expect version stage coverage about 45/10,492 = 0.4% and vote attribution under 4.7%), `validate_bill_stages --jurisdictions sc`, the vote-label counts, the count of SC documents, unmarked, flagged and with-comparison equal to your lines, none of the other states changed, whole-table totals match; then one `reply-verified-sc-<date>` note. I cannot check RDS-side lag.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
