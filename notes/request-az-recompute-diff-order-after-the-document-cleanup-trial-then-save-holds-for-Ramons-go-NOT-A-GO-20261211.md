# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go): Arizona `recompute-diff-order az` after the document clean-up, trial then save, core `50e7a6a8`. OPEN-1075, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted. The Arizona clean-up (go `8598cea`, 30 removed) is done and read back (`reply-verified-hi-az-mi-document-cleanups-read-back-equal-prod-and-recompute-trials-measured-NOT-A-GO-20261211.md`). Ramon's go for the clean-up said "NOT approved: any recompute": this recompute needs his own words. Shape follows the Ohio request (`d319ef11`, `de2b0823`) and the New Jersey and Connecticut trial-then-save notes. Arizona is second of three (Hawaii, Arizona, Michigan); one state at a time.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below).
2. **Part 1 (read-only trial, no go needed once Part 0 holds):** `recompute-diff-order az --dry-run --list <new file>`, twice. Paste the exact lines and the list's row count and md5. Stop if they are outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming Arizona and the numbers Part 1 printed):** `recompute-diff-order az --commit --list <new file>`, once, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (all zero), then one report note, then stop until I post `reply-verified`.

## Why (plain words)
The clean-up removed 30 stale "Senate Engrossed Version (date)" documents and, in the same step, cleared the comparison pointer of the 4 current documents that had been compared against them (SCR 1001: one "HOUSE - Federalism, Military Affairs & Elections" paper; SCR 1012: three "HOUSE - Appropriations - Strike Everything" papers). Their comparison text stayed; only the pointer to the paper it was made against is empty. The recompute puts the pointer back (to "Senate Engrossed Version") and changes no comparison text.

## The code (Route B: a throwaway export, no restart, no change to the host's own core)
**Core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc`**: `git archive 50e7a6a86031a0a7ce91d58af7cd8ec351e037fc openstates` from the DDP core fork into an empty scratch folder; run with `PYTHONPATH=<that folder>` and the production virtualenv's Python. Prove it (paste the lines): `python -c "import openstates; print(openstates.__file__)"` prints the export's path; `md5sum <export>/openstates/cli/text_extract.py` prints **`bb78423d80ea31c9f82842be49116ad2`** (my export of that commit). The trial below ran on exactly this export. Every write in `recompute-diff-order` sits under `if commit` (read in this export); a dry run writes only the change list you name.

## Gates (before Part 1, again before Part 2)
* Nothing in flight for Arizona: no scrape, archive, load, clean-up, recompute or ddp-sync job in the last 10 to 12 minutes. **Arizona's scrape: weekly floor, Wednesday 12:00 UTC** (ddp-sync `openstates_scrape.timing`; the dynamic cadence can raise it to nightly: read ddp-sync's current tempo for Arizona; next Wednesday start 2026-12-16 12:00 UTC); its archive and LegBot run straight after (about 5 hours measured for the weekly states). Not from the scrape start until the archive ends, and not while a manual Arizona trigger is running (409 means a run is going). Run no archive between Part 1 and Part 2.
* **Part 2 only:** record "now" (UTC) as the restore point; a mode-600 backup of the diff columns (`diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`) of Arizona's documents (9,228 rows) before the write; a repeat dry run just before reads inside the band.

## Part 0: baselines (read-only; paste the rows; mine are the Mac replica's, equal to your clean-up report)
```sql
-- documents (Mac: 9228), distinct (bill, address) (9228), not-a-version (16), baselines set (4543)
select count(*) as documents, count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:az/government';
-- stale by the tool's rule (Mac: 0)
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:az/government') x;
```
**If documents differ from 9,228 (Arizona's weekly run may have added some), run Part 1 and report; do not assume the expected lines.**

## Part 1: the trial (read-only)
`PYTHONPATH=<export> os-text-extract recompute-diff-order az --dry-run --list <lasting path>/az-recompute-trial1-<date>.csv`, then the same with `...trial2...` (the two must read identically).
**Expected (MEASURED on the Mac replica after your clean-up, 12-11 02:50 UTC, this export, run twice, identical):**
```
az: [DRY RUN] 2226 bills checked | unchanged=9228 corrected=0 nulled=0
az: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=16
az: [DRY RUN] diff_baseline_id: set=4 changed=0 cleared=0
  change list: <path> (4 documents)
```
The list's 4 rows: SCR 1001 (1) and SCR 1012 (3), comparison `unchanged` (text untouched), old baseline empty, new baseline "Senate Engrossed Version". My list's md5 (same on both runs): `406524566617a1258ccf457464b28aff` (it holds Mac document ids; compare the rows).
**Band for a save: `corrected=0` (0 to 5 tolerated), `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=16`, `diff_baseline_id set=4` (4 to 6), `changed=0` (0 to 5), `cleared=0`. STOP and report, do not save, if:** `nulled` is above 0; `corrected` or `changed` is above 5; `set` is above 6; `is_bill_version set` or `changed` is above 0, or `not_a_version` is not 16; `cleared` is above 0; the two trials differ; the output names another state; a traceback; `openstates.__file__` or the md5 line is not as stated.

## Part 2: the save (HOLDS for a go note)
1. Gates; restore point "now"; mode-600 backup of the diff columns; fresh trial identical to Part 1 and inside the band.
2. One run: `PYTHONPATH=<export> os-text-extract recompute-diff-order az --commit --list <lasting path>/az-recompute-commit-<date>.csv`. Paste the lines, the list's row count (header plus rows) and md5, start and end times.
3. **A second dry run right after must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0` (`not_a_version=16`), `diff_baseline_id: set=0 changed=0 cleared=0`.
4. Read-back: documents 9,228; not-a-version flags 16; **baselines set 4,547** (4,543 plus the 4); errors 0.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Arizona recompute-diff-order save as in the note: ONE commit, only if a fresh trial reads corrected 0, set 4, nulled 0"

## Standing statement
This request stays **NOT A GO** until a `go-` note carries Ramon's own words quoting the Arizona trial numbers.

## Not authorized
Any commit without a go naming Arizona and these numbers; any other state or `all`; a relabel, a refresh or re-extract, a scrape, archive or people load; LegBot; Voatz; switch-on; `replica_routing`; manifest, restart or rollout; core #284 or any core pin move; a clean-up run; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any value or secret in a reply.

## Rollback
The restore point recorded in Part 2 is the last resort, only if Ramon asks. The change list records the old (empty) baselines; the mode-600 backup holds the diff columns of all 9,228 rows.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Arizona documents 9,228; baselines 4,547 and the 4 documents pointing at "Senate Engrossed Version"; every comparison text byte-equal to before (counted by hash); not-a-version flags 16; stale 0; versions 4,905; `quality_check.py --structural az`; a repeat trial reading all zero; other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which matched your clean-up report); the host's ids; whether Arizona takes new documents before the save.

Tickets: OPEN-1075, OPEN-1534; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
