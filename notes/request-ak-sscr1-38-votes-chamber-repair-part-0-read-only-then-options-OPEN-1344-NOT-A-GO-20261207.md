# REQUEST (NOT A GO; Part 0 is read-only): repair the 38 Alaska votes filed under the wrong chamber (SSCR 1, 2025-03-19), Part 0 first; the run itself waits for Ramon's choice of route. 2026-12-07 (Mac side, Onboard New States; OPEN-1344, OPEN-978)

This is a request, not a go; I quote none. Part 0 can run now. Nothing runs after it until a go names this file and the route.

## What I need from you
1. **Part 0 (read-only):** the stored state of SSCR 1, the live scrapers image, and the baselines below.
2. **Nothing else yet.** Part 1 describes the two possible routes so Ramon can choose; it is not a request to run either.

## Why (plain words)
The House vote Y18 N22 on SSCR 1 (2025-03-19, `ocd-vote/19ce4975-d4dd-421b-ba14-a50b0e7d8b03` on the Mac replica) is stored under the **Senate** with 40 voters, 38 of them with no person attached. The scraper fix (openstates-scrapers #458, OPEN-1337) takes the chamber from the vote itself, but only for votes scraped after it. Alaska's scrape is incremental, so a normal run will not re-read SSCR 1. The 594-vote relink (your request 1c7d263) does **not** fix these 38: their stored chamber is wrong, so the House seats cannot match them.

## What I found that changes the shape of the ask (from the code, read on the Mac)
**A one-bill run is not available for Alaska.** The collector passes `bill_no=` through, but Alaska's scraper is `def scrape(self, chamber=None, session=None)` (`scrapers/ak/bills.py`): it takes no `bill_no=` and no `start=`, it ignores `chamber` (it decides each bill's chamber itself), and it walks the whole session's bill list. An entry `34 bill_no=SSCR 1` would reach it as an unexpected keyword and fail, as Mississippi's would have (your 11-27 note). So the smallest Alaska run is **the whole session `34`** (about 857 bills). **A preview run that writes nothing cannot be launched from your host** (ECS is denied to it) and no scrape runs on the Mac. So the "preview" here is the Part 0 list of what is stored now; the run's effect is described, not rehearsed.

## Part 0. Read-only, now (production; paste the lines)
0a. **What is stored now for SSCR 1** (names, counts, ids; no voter names):
```sql
SELECT ve.id, ve.start_date, ve.motion_text, ve.motion_classification, ve.result,
       o.classification AS chamber, count(pv.id) AS voters, count(pv.voter_id) AS linked
FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id = ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
LEFT JOIN opencivicdata_personvote pv ON pv.vote_event_id = ve.id
WHERE s.jurisdiction_id LIKE '%state:ak/%' AND s.identifier = '34'
  AND replace(b.identifier, ' ', '') = 'SSCR1'
GROUP BY ve.id, ve.start_date, ve.motion_text, ve.motion_classification, ve.result, o.classification
ORDER BY ve.start_date, ve.id;
```
Expected from the Mac replica: **3 events**; the 2025-03-19 House vote Y18 N22 under `upper`, 40 voters, **2 linked** (Rauscher, Tilton, through their Senate roles), the other two events unaffected. If the count or the numbers differ, tell me and stop.
0b. **Alaska baselines (production):** vote events in session 34 (expected **1,077**), person votes (expected **34,340**), blank person votes (expected **632**, or **38** after the relink of 594 has been committed, if it has), the 5 relabelled `passage` votes (your b8edeee).
0c. **The live scrapers image:** revision and tag, and the scrapers commit inside it, as far as you can read it (the PM's registration notes say v146 to v148 carry #458; your note b8edeee shows `7106db94b` is the live rule commit). If you cannot read the task definition from this host, say so.
0d. **How long the first Alaska scrape ran** (the run `ak-...` of 12-06 02:00 UTC: start, end of collection, end of load), from ddp-sync's log: it tells Ramon what a whole-session run costs.

## Part 1. The two routes (for Ramon's choice; NOT asked to run)
**Route A, one bill, needs a code change first:** a small scrapers PR so Alaska takes `bill_no=` (the pattern AZ, FL, MA, MI, NY and UT already use; MA's `with_paper_pairs` handles related papers), then a new scrapers image, then `?sessions=34 bill_no=SSCR 1`. Cost: a build, a review, an image release (Ramon's go), then a tiny run. Effect: only SSCR 1's three events are re-written.
**Route B, the whole session, no code change, on the live image:** the ddp-sync manual trigger from SYNC-181: `?sessions=34&full=true` for `ak` (cloud path; takes the state's lock; no hand-launched ECS task). It re-reads all 857 bills and re-imports them.
* **The vote rule you must know (RUNBOOK, OPEN-437):** for every bill the run imports with at least one vote event, the importer deletes that bill's other stored vote events that the run did not write again. So every Alaska bill with votes has its events replaced by what the scraper yields today. For SSCR 1 that deletes the wrong-chamber event and writes the House event under `lower`. For other bills it should write the same events again; **the risk is a bill whose events the scraper no longer yields, which would lose them, and a vote event whose id changes** (the relabel of the 5 comes back from the rule on the live image; a manual relink of the 594 would be redone by the importer's own linking, since the people file now has the House roles).
* **Before any Route B go**, I would ask for: the Part 0 baselines before, the same counts after (events 1,077, person votes, blanks), a check that the 5 relabelled votes still read `passage`, and the 3 SSCR 1 events read back with the House vote under `lower`. A run's own lock also refuses the nightly meanwhile.
**My recommendation:** Route A if Ramon wants only the 38 fixed; Route B only if he also wants every Alaska bill re-read under the people and scraper fixes in one pass. I am not asking you to choose; Ramon decides, through the PM.

## Not authorized
Any run, trigger, scrape, import, re-import or relink for Alaska; deleting any vote; any other state; `all`; Voatz; a hand-launched `aws ecs run-task`.

## What I did not verify
That the live image's Alaska scraper behaves as the code on `main` reads (I could not read the image); whether the importer updates the old event in place or deletes and re-creates it (OPEN-437 says deletes the ones not re-written); the scrape's duration (0d asks).

Tickets: OPEN-1344 (this), OPEN-1337 (scraper fix, merged), OPEN-1336 and OPEN-1345 (people file and relink), OPEN-978; RUNBOOK "A targeted bill_no= rescrape is not additive".

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
