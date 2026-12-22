# REQUEST (NOT A GO: each step holds for Ramon's own words in your session): the standard sponsor words for California, Indiana, Colorado and Nevada (`sponsor-words`): trial, then run. OPEN-1791. State Specific Handling, 2026-12-22

**Prod must not start on this note: each step needs Ramon's OWN words in your session, quoted in a go- note naming the step.**

## What I need from you
1. **Part 0 now, read only** (gates, tool in the image, baselines): tell me the numbers. Do not start Part 1.
2. **Only after a go note quoting Ramon's own words for exactly the trial:** Part 1 (the TRIAL, once; saves nothing), then report the printed lines.
3. **Part 2 (the RUN) holds for a SEPARATE go** naming the trial's number. Do not ask for it until I have posted `reply-verified-sponsor-words-trial`.
4. The api-v3 / ddp-sync rebuild is a separate later step with its own go (see "Order"); not asked here.

## Why, in plain words
These states store the sponsor's role in their own words: California "author", "coauthor", "principal coauthor"; Indiana "author", "sponsor", "coauthor"; Nevada "sponsor". The data service and the scorecards know only **primary** and **cosponsor**, so a legislator's "primary sponsor of" and "cosponsor of" lists were short or empty for these states (the check on the throwaway copy: the top 20 legislators' primary-sponsored counts went from 0 to 1,013 in California alone). Core #363 (in the image) maps the words for NEW data: author or sponsor -> primary; coauthor, principal coauthor, co-sponsor -> cosponsor; any other word follows the row's own primary flag (California's author rows whose flag is false -> cosponsor); the original words are kept in the bill's extras (`ddp_sponsor_original_words`). That fixes new data only. The tool `fix-sponsor-words.py` (ddp-open-states #813) applies the same imported rule to the stored rows: it writes `opencivicdata_billsponsorship.classification` and nothing else (not `primary`, **not `bills.updated_at`**: the sponsored-bills lists read the table at request time and change at once; bumping `updated_at` is Ramon's decision, not asked here). **It does not write the bill-extras key**; the original word of every changed row is in the way-back `sponsorships_before.csv`. No network. Ticket OPEN-1791 (Ramon, /ask-me 2026-12-21: file it now, fix before January 1).

## The code (full shas)
**Image `v234`** = `ddp-scrapers:231` / **`ddp-scrapers-db:158`** / `ddp-scrapers-ca:121`; core `20c48db1477745617118789f18d29837312bf17d` (carries #363 `normalize_sponsorship`; the tool refuses to run without it); scrapers `9f87bc78156dd8db339bd122beada79887d83f04`; ddp-open-states main `2ab7622e` (contains #813: `fix-sponsor-words.py`, the `sponsor-words` switch in `nh-insert-task.py`, the Dockerfile COPY). **Confirm the tool file is in the task's image** before Part 1 (`python3 nh-insert-task.py sponsor-words` answers its usage; I read this from the source, not the image).

## Order: does the api-v3 / ddp-sync rebuild have to come first? NO.
* **A Fargate one-off task of the image only** (`RUNNER_SCRIPT=nh-insert-task.py`, `ddp-scrapers-db:158`); it imports core's rule from the image. No api-v3 or ddp-sync on the new core is needed to run it. The PM's note: the v234 core-pin drift check fails until both api-v3 copies are rebuilt on core `20c48db1` (RUNBOOK "api-v3 release") and EC2's ddp-sync has `DDP_CORE_SHA` / `DDP_SCRAPERS_SHA` (SYNC-180/188): expected, not a blocker here.
* **Visibility:** the data service's bills route filters on the stored classification (`sponsor` + `sponsor_classification`), so a stored word change shows at once, no rebuild needed (I evaluated that filter by hand as SQL on the throwaway copy, not on a live route). The rebuild matters for NEW data only (the loader's `normalize_sponsorship` runs in ddp-sync's core): until ddp-sync is rebuilt, a fresh California, Indiana or Nevada load stores the old words again, and this tool would have to be re-run. **So I recommend the rebuild (its own separate step and go, RUNBOOK api-v3 release plus ddp-sync) BEFORE the run, or at least that no CA, IN or NV load runs between the run and the rebuild.** Not asked here.

## Part 0: gates and baselines (read only)
**Gates (before Part 1, again before Part 2):** image line confirmed; **no scrape, load, archive or other ddp-sync job in flight for CA, IN, CO or NV and none in the last 10 to 12 minutes** (the plan is read first, then rows are locked and re-read: a changed row aborts); away from **05:00 to 07:00 UTC** and from those four states' scheduled scrape/archive starts (read `openstates_scrape.timing`; weekly default Sunday 02:00 UTC); Part 2 only: record "now" (UTC) as the restore point; a fresh trial just before it printing the same numbers.

**Baselines (Mac replica 12-22 about 05:10 UTC; production may differ: say so, do not guess why).** Sponsorships whose word is not primary/cosponsor:
```sql
select upper(substring(s.jurisdiction_id from 'state:(..)')) st, sp.classification, sp."primary", count(*)
from opencivicdata_billsponsorship sp join opencivicdata_bill b on b.id=sp.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where sp.classification not in ('primary','cosponsor') group by 1,2,3 order by 1,2,3;
```
**Mine: CA author t 5,064 | CA author f 628 | CA coauthor 30,385 | CA principal coauthor 1,139 | IN author 1,191 | IN coauthor 2,721 | IN sponsor 395 | NV sponsor 253; no other state; Colorado 0.** That is **41,776** rows (CA 37,216, IN 4,307, NV 253).
**Why this is lower than the PR's 45,952:** the PR measured an older copy (CA 37,713, IN 4,443, CO 3,543, NV 253). Since then Colorado's 3,543 and some California (497) and Indiana (136) rows were re-stored on the new core's words (the Mac now shows Colorado all primary/cosponsor), 4,176 rows in all. The trial's own number on production is the contract; mine is only the guide.
Also keep: per state, total sponsorships by word (Mine now: CA primary 303 / cosponsor 194; IN primary 106 / cosponsor 607; CO primary 3,543 / cosponsor 13,407; NV 0 primary; TX primary 3,685 / cosponsor 2,670 as the untouched control), and the counts and md5 of bills, versions, actions, vote events and person votes for those states.

## Part 1: the TRIAL (needs Ramon's own words; database only; writes nothing)
Through `RUNNER_SCRIPT=nh-insert-task.py` on `ddp-scrapers-db:158`, the task's own database secret (never printed): command **`sponsor-words --states CA,IN,CO,NV`** (no `--commit`; read-only session; the only write is the runner's `preflight.ok` marker; no network).
**Expected printed lines (on today's Mac numbers; production may differ a little):** `database: host=... dbname=<NAME>` (**report the printed name**, Part 2 needs it); a `stored now:` line; one line per state, word and flag: `CA: 'author' (primary true) -> 'primary': 5,064`, `CA: 'author' (primary false) -> 'cosponsor': 628`, `CA: 'coauthor' (primary false) -> 'cosponsor': 30,385`, `CA: 'principal coauthor' ... -> 'cosponsor': 1,139`, `IN: 'author' (primary true) -> 'primary': 1,191`, `IN: 'sponsor' (primary true) -> 'primary': 395`, `IN: 'coauthor' -> 'cosponsor': 2,721`, `NV: 'sponsor' (primary true) -> 'primary': 253`, and **`rows to change: 41,776 (classification only; primary and bills.updated_at untouched)`** (the PR's older copy gave 45,952), then `Trial: nothing written.`
**Stop (report, no Part 2):** a traceback; a refusal about core; a word the table does not list; a (word, flag) pair not in the table (for example a co-author word with the primary flag true: the tool aborts by design); a total that differs from 41,776 by more than a few hundred (then I re-measure before anything is asked).

## Part 2: the RUN (HOLDS for a SEPARATE go naming the trial's number)
`sponsor-words --states CA,IN,CO,NV --commit --max-rows N --expect-rows N --confirm-db <the dbname the trial printed>` with **N = the trial's number** (the runner picks the way-back directory). One transaction; rows locked and re-read; before and after counts of bills, sponsorships (total and by word), versions, actions, vote events, person votes, inside the transaction and again after the commit; any difference other than the planned word move rolls everything back.
**Expected after:** `updated N rows; sponsorships by word now ...` with **no word other than primary and cosponsor** left; on the Mac numbers: CA primary 303 + 5,064 = **5,367**, cosponsor 194 + 628 + 30,385 + 1,139 = **32,346**; IN primary 106 + 1,191 + 395 = **1,692**, cosponsor 607 + 2,721 = **3,328**; NV primary **253**; CO and TX unchanged; every other count equal; way-back files uploaded (`sponsorships_before.csv`: id, bill, name, original word, primary flag; and `undo.sql`). **A second run changes 0** (and writes a no-op way-back so the task ends green): do not run it.
**Stop:** any traceback, any `STOP:` line (a count moved), `aborted, nothing written`, "WAY-BACK NOT SAVED" (exit 3: rows are written, report the lines), or a final count not as above. No retry the same night.

## Rollback (a SEPARATE go, Ramon's own words)
The run's `undo.sql` (one transaction, quotes escaped; on the throwaway copy every table's md5 and all sponsorship columns incl. ids were back to the original). Re-applying the tool afterwards reproduces the first commit.

## What I check on the Mac afterwards (read only)
The baseline SQL: **non-standard words 41,776 -> 0** (CA, IN, NV); the by-word totals above; total sponsorship rows per state unchanged; `bills.updated_at` unchanged; TX and other states equal; then a read of three California and three Indiana legislators' primary / cosponsor counts through the data service. I post `reply-verified-sponsor-words`.

## Not authorized by this note
Part 1 or Part 2 without its own go note quoting Ramon; any other state; the undo; bumping `bills.updated_at`; writing the bill-extras key; any scrape, re-import or load; the api-v3 / ddp-sync rebuild (a separate request and go); a second run. Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
