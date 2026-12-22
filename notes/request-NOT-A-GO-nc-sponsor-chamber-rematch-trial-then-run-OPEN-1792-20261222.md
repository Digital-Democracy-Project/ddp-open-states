# REQUEST (NOT A GO: each step holds for Ramon's own words in your session): North Carolina, the surname-only sponsors get the member the bill's chamber settles (`sponsor-chamber`): trial, then run. OPEN-1792. State Specific Handling, 2026-12-22

**Prod must not start on this note: each step needs Ramon's OWN words in your session, quoted in a go- note naming the step.**

## What I need from you
1. **Part 0 now, read only** (gates, tool in the image, baselines): tell me the numbers. Do not start Part 1.
2. **Only after a go note quoting Ramon's own words for exactly the trial:** Part 1 (the TRIAL, once; it saves nothing), then report the printed lines.
3. **Part 2 (the RUN) holds for a SEPARATE go** naming the trial's number. Do not ask for it until I have posted `reply-verified-nc-sponsor-chamber-trial`.
4. The api-v3 / ddp-sync rebuild is a separate later step with its own go (see "Order"); it is NOT asked here.

## Why, in plain words
718 of North Carolina's 26,208 stored sponsor rows have no person (2.7%): the legislature prints only a surname ("Smith", "Johnson", "Jones", "Jackson") and members of both chambers share it. Core #364 and #365 (in the image) teach the loader to settle such a surname by the bill's own chamber, **for North Carolina only** (`SPONSOR_SAME_CHAMBER_TIEBREAK = True`; in other states a sponsor can sit in the other chamber, so it is off there; NC has 0 single-chamber sponsors of the other chamber among 25,490 resolved ones). That fixes NEW data only: an incremental scrape never re-reads old bills. The tool `rematch-sponsor-chamber.py` (ddp-open-states #815) applies the same rule to the stored NC rows, by calling core's own method, so it cannot disagree with the loader. It writes `opencivicdata_billsponsorship.person_id` and nothing else; **never `bills.updated_at`** (an `updated_since` reader will not re-fetch these bills; the legislator "sponsored bills" lists read the table at request time, so they change at once; bumping `updated_at` is Ramon's decision, not part of this request). No network. Ticket OPEN-1792 (Ramon, /ask-me 2026-12-21: file it, do not hold launch; his 12-19 rule: fix before the waiver).

## The code (full shas)
**Image `v234`** = `ddp-scrapers:231` / **`ddp-scrapers-db:158`** / `ddp-scrapers-ca:121`; core `20c48db1477745617118789f18d29837312bf17d` (carries #364/#365: the tool exits "nothing written" on a core without the method); scrapers `9f87bc78156dd8db339bd122beada79887d83f04`; ddp-open-states main `2ab7622e` (contains #815, merge `77ffcb44`: `rematch-sponsor-chamber.py`, its `sponsor-chamber` switch in `nh-insert-task.py`, the Dockerfile COPY). **Please confirm the tool file is in the task's image** before Part 1: `python3 nh-insert-task.py sponsor-chamber` answers its usage line / the container holds `rematch-sponsor-chamber.py` (I read this from the source at `2ab7622e`, not from the image).

## Order: does the api-v3 / ddp-sync rebuild have to come first? NO for the tool; YES before any NC re-import.
* **The tool is a Fargate one-off task of the image only** (`RUNNER_SCRIPT=nh-insert-task.py` on `ddp-scrapers-db:158`; it imports core from the image). It does NOT need api-v3 or ddp-sync on the new core. The PM's note says the v234 core-pin drift check fails until both api-v3 copies are rebuilt on core `20c48db1` (RUNBOOK, "api-v3 release") and EC2's ddp-sync has `DDP_CORE_SHA` / `DDP_SCRAPERS_SHA` (SYNC-180/188): that is expected and does not block this tool.
* **Visibility:** the legislator sponsored-bill lists read the sponsorship table when asked, so the website shows the change at once, with no rebuild. **The rebuild is its own ordering step with its own go** (one release shared with OPEN-1791, 1794, 1795).
* **Important for the rest of the order (my inference from how the loader works, NOT tested):** an NC **re-import** stores sponsors through the loader that runs inside ddp-sync, on ddp-sync's core. If an NC re-import (OPEN-1795) ran on a ddp-sync still on the old core, it would store these sponsors the old way. So the ddp-sync rebuild must come **before** the OPEN-1795 re-import, and this tool should run **before or after** it but never while an NC load runs.

## Part 0: gates and baselines (read only)
**Gates (before Part 1, again before Part 2):** the image line above confirmed; **no North Carolina scrape, load, archive or other ddp-sync job in flight and none in the last 10 to 12 minutes** (the tool says: run it when no NC load is running; the lock and re-read catch a changed row, not a changed membership table); away from **05:00 to 07:00 UTC** and from NC's scheduled scrape/archive start (read `openstates_scrape.timing` for nc; the weekly default is Sunday 02:00 UTC, so not then); **Part 2 only:** record "now" (UTC) as the restore point, and a fresh trial just before it printing the same numbers.

**Baselines (Mac replica 12-22 about 05:10 UTC; production may differ a little: say so):**
```sql
-- NC sponsorships: total, without a person, without a person AND typed person.   Mine: 26,208 | 718 | 714
select count(*), count(*) filter (where sp.person_id is null),
       count(*) filter (where sp.person_id is null and sp.entity_type='person')
from opencivicdata_billsponsorship sp join opencivicdata_bill b on b.id=sp.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nc/government';
-- NC bills.  Mine: 2,347
```
Also keep the counts the tool prints itself (it counts bills, sponsorships with / without a person, versions, actions, vote events, person votes) and, for Part 2's read-back, the count and md5 of NC's bills, versions, actions, vote events and person votes (mine on the Mac: vote events 1,517, person votes 132,638).

## Part 1: the TRIAL (needs Ramon's own words; database only; writes nothing)
Through `RUNNER_SCRIPT=nh-insert-task.py` on `ddp-scrapers-db:158`, with the task's own database secret (never printed): command **`sponsor-chamber --state NC`** (no `--commit`; the default is a trial in a read-only session; the only write anywhere is the runner's tiny `preflight.ok` marker; no network).
**Expected printed lines (throwaway copy of the Mac data, my check 12-21; production a little different):**
* `database: host=... dbname=<NAME>`: **report the printed `dbname`** (Part 2 needs it).
* a `stored now:` line (bills 2,347, sponsorships 26,208, with a person 25,490, without 718, plus versions, actions, vote events, person votes);
* one line per (session, chamber, name): **2025 upper Smith 326 (Kandie Smith), Jones 74 (Dana Jones), Johnson 92 (Todd Johnson), Jackson 33 (Brent Jackson); 2025 lower Johnson 184 (Jake Johnson); 2025E1: lower Johnson 1, upper Jackson 1, Johnson 1, Jones 1**;
* **`rows to change: 713 (person_id only; bills.updated_at untouched); rows left without a person in NC: 5 of 26208`**, and `Trial: nothing written.`
The 5 that stay: 4 committee sponsors typed organization and 1 person-typed row "Appropriations" (no member fits).
**Stop rules (report, do not run Part 2):** a traceback; a "nothing written" refusal about core (wrong image); `rows to change` not about 713 (production may differ by a few; anything outside 700 to 725, or any name or chamber line not in the table, is a stop and I re-measure); any NC surname resolved to a person in the OTHER chamber than the bill.

## Part 2: the RUN (HOLDS for a SEPARATE go naming the trial's number)
`sponsor-chamber --state NC --commit --max-rows N --expect-rows N --confirm-db <the dbname the trial printed>`, where **N is the number the trial printed (expected 713)** (the runner picks the way-back directory, `--list`). The tool locks the rows, re-reads them, counts before and after in one transaction and rolls back on any difference; a fresh read after the commit re-checks.
**Expected after:** `updated 713 rows; now 26,203 sponsorships with a person, 5 without of 26,208; every other count equal`; way-back files uploaded by the runner (`sponsorships_before.csv`, `undo.sql`). NC unresolved share 2.7% -> 0.019%. **Idempotent:** a second run prints `nothing to change`; do not run it.
**Stop:** any traceback, any `aborted, nothing written` line, a count other than the above, or **`STOP: the commit IS done ... the fresh read after it differs from the plan`** (the commit happened: report at once, do not undo, the way-back is named in the line). A "WAY-BACK NOT SAVED" (exit 3) means rows written with no undo file: report the printed lines, they are the record. No retry the same night.

## Rollback (a SEPARATE go, needs Ramon's own words)
The run's `undo.sql` (one transaction; puts `person_id` back to empty for each changed row, only while it still holds the person this run set; it cannot tell a later re-assignment of the SAME person from this run's). On the throwaway copy it restored 25,490 with / 718 without and identical table fingerprints.

## What I check on the Mac afterwards (read only, once the replica catches up)
The baseline SQL: NC sponsorships **26,208 total, 718 -> 5 without a person (person-typed 714 -> 1)**; bills, versions, actions, vote events (1,517), person votes (132,638) equal; the four surnames' rows by session and chamber as in the table; other states unchanged. Then a spot read of three legislators' sponsored-bill counts through the data service (Smith, Johnson, Jones). I post `reply-verified-nc-sponsor-chamber`.

## Not authorized by this note
Part 1 or Part 2 without its own go note quoting Ramon; any other state (the tool refuses others by design); the undo; bumping `bills.updated_at`; any NC scrape, re-import, archive or load; the api-v3 / ddp-sync rebuild (a separate request and go); a second run. Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
