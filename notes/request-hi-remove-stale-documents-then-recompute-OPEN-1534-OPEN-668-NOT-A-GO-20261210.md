# REQUEST (NOT A GO; Part 1 reads only, Parts 2 and 4 HOLD for Ramon's go): Hawaii `remove-stale-documents hi`, then `recompute-diff-order hi`, on core `d8719e90`. OPEN-1534, OPEN-668, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. Modelled on the Vermont request (`request-vt-remove-stale-documents-then-recompute-OPEN-1068-OPEN-1491-NOT-A-GO-20261210.md`, commit `e690e769`); ORDER: this clean-up runs only AFTER Vermont's clean-up (request e690e769, Ramon's go ec88bf2f) has been reported by prod and read back by ONS; one state at a time; Hawaii is first after Vermont in Ramon's order (Hawaii, Alabama, Maryland, Nevada, Arizona, Iowa, Michigan, Massachusetts). The dry-run numbers below were re-read on the Mac on 2026-12-10 (about 17:15 ET) and are unchanged. Written by the Onboard New States session.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only dry run, no go needed once Part 0 holds):** `os-text-extract remove-stale-documents hi` WITHOUT `--commit`. Paste the exact lines. Stop if they differ from the expected ones.
3. **Part 2 (the clean-up commit; HOLDS for a go note from Ramon naming Hawaii):** `remove-stale-documents hi --expect 10701 --list <file>`, once.
4. **Part 3 (read-only recompute dry run, after Part 2 is read back):** `recompute-diff-order hi --dry-run`. Paste the lines. Stop if outside the band.
5. **Part 4 (the recompute commit; HOLDS for a go note naming Hawaii and the count Part 3 printed).** Then stop until I post `reply-verified-hi-cleanup-and-recompute`.

## Why (plain words)
Hawaii holds 21,479 saved documents for 10,778 distinct (bill, address) pairs, and 10,708 versions. 10,771 documents are stale: their (version note, date) match no version of their bill. All 10,771 were created on 2026-11-23, the day of the first Hawaii archive. Cause, read from the data and the scraper history: the scraper change OPEN-804 (scrapers commit `46eea2674`, 2026-11-23) renamed Hawaii versions from the file name ("HB900", "SB1128_SD1") to the stage ("Introduced", "Senate Draft 1") and made proposed drafts, floor amendments and messages plain documents instead of versions. The archive keys a document on (bill, note, date, address), so the next archives (2026-11-24 and 25) saved each paper again under its new note and the old row stayed (core's `remove-stale-documents` docstring, OPEN-564). api-v3 serves rows by (bill, note, date, address), so the old rows are never served, but the recompute and the search projection walk every row.

Measured on the Mac replica today (re-run, not copied):
* documents 21,479; distinct (bill, address) 10,778; versions 10,708; not-a-version flags 0; baselines set 4,574 (none point at a stale row; no stale row has a baseline).
* stale rows 10,771, all created 2026-11-23; their date is empty on every row and every note is a file-name stem (no space). Current rows were created 2026-11-24 (5,331), 2026-11-25 (5,370) and 2026-12-06 (7).
* **10,701** stale rows have a current row with the same bill, address and sha256 (the tool's guard): these are removed. Their old note maps one-to-one onto a stage name (10,701 distinct old-to-new pairs seen, for example `SB3026` to `Introduced`, `HB2283_HD1` to `House Draft 1`).
* **70** stale rows are kept as "last copy" (`kept_last_copy=70`): their address has NO current row at all (39 "_PROPOSED" drafts such as `SB894_SD1_PROPOSED`; 31 other papers that OPEN-804 stopped listing as versions; I did not itemise those 31). All 70 are on 56 bills that still have current documents, all 70 have an S3 archive location, none has a hash that differs from a current row at the same address (that case is 0). They stay as the only saved copy of those papers; the clean-up does not touch them. **The 70 kept-as-last-copy rows are NOT removed by this ask.**
* `kept_no_file_hash=0`.

## The code (full sha)
**Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`**, from a throwaway copy on `PYTHONPATH` as in the Vermont note: the production virtualenv's Python, outside the host's own core checkout. Prove it (paste the lines): the copy's commit equals the full sha; `openstates.__file__` points at the copy; `os-text-extract remove-stale-documents --help` and `recompute-diff-order --help` run from that copy. (I ran the same tool from a copy of this core on the Mac; origin/main of the core fork is newer, `8c745432`; the clean-up and recompute commands are the ones in `d8719e90`, which the Vermont note uses.)

## Gates (before Part 1, again before Part 2 and before Part 4)
* Nothing in flight for Hawaii: no scrape, archive, load, recompute or ddp-sync job in the last 10 to 12 minutes. **Hawaii's weekly scrape starts Sunday 02:00 UTC** (default timing; read ddp-sync's timing list for any override) and its archive and LegBot run straight after: not Sunday 02:00 to 04:30 UTC, and not while a manual Hawaii trigger is running (409 means a run is going).
* **Parts 2 and 4 only:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time); a repeat dry run just before reads the same numbers; keep the change list (mode 600) and a mode-600 backup copy.

## Part 0: baselines (read-only SQL; paste the rows; mine, measured on the Mac replica, are in the comments)
```sql
-- documents (Mac: 21479), distinct (bill, address) (Mac: 10778)
select count(*) as documents,
       count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:hi/government';
-- versions (Mac: 10708)
select count(*) as versions from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:hi/government';
-- stale by the tool's rule (Mac: 10771; of which with a current row at the same address and hash: 10701)
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:hi/government') x;
```
Hawaii may have taken new documents since my read (the 12-06 rows show it can: 7 current rows came then). **If documents or stale differ from mine, run Part 1 and report; do not assume the expected line.** Stop (no Part 2) if the dry run's `removed` is not 10,701.

## Part 1: dry run of the clean-up (read-only)
`PYTHONPATH=<the copy> os-text-extract remove-stale-documents hi` (no `--commit`).
**Expected (Mac dry run, same core, today):**
```
hi: [DRY RUN] documents=21479 stale=10771 removed=10701 kept_last_copy=70 kept_no_file_hash=0
  after: documents=10778 distinct (bill, address)=10778 removed_versions=10701
```
**Stop and report (do not commit; do not guess why) if any number differs, the output names another state, or there is a traceback.** The command removes only rows whose note and date match no current version AND where a current row has the same address and sha256; it re-plans inside one transaction and aborts if anything changed; it writes database rows only: **S3 files are untouched** (core's docstring: "The files themselves are untouched ... the archive copy in S3 stays where it is"; the code issues no S3 call).

## Part 2: the clean-up commit (HOLDS for a go note naming Hawaii)
1. Gates, restore point, repeat dry run identical to Part 1.
2. One run, all-or-nothing, never retried with another number: `PYTHONPATH=<the copy> os-text-extract remove-stale-documents hi --expect 10701 --list <lasting path>/hi-remove-stale-<date>.csv`. Paste the committed line, the list's row count (10,701 plus header) and md5, start and end times.
3. Read-back (the Part 0 SQL again): **documents 10,778; distinct (bill, address) 10,778; versions 10,708; not-a-version flags still 0; baselines set 4,574 (unchanged: no stale row held one)**. A repeat dry run reads `stale=70 removed=0 kept_last_copy=70` (the 70 stay).
4. Risks (say so to Ramon): the removed rows are the old copies of papers the current rows still hold (same file, same hash); nothing is lost and nothing a reader sees changes; the 70 papers OPEN-804 no longer lists stay as saved documents. Hawaii LegBot is ON (`legbot_replica` true): LegBot reads versions through api-v3, which serves only the current rows (`api/bills.py` matches on bill, note, date; the old rows never match), so no LegBot artifact or api-v3 answer changes; I did not read ddp-sync's LegBot code for Hawaii, so this part is from api-v3 only. The search projection (`api/search_projection.py`) walks every row, so after the clean-up its Hawaii document rows fall from 21,479 to 10,778.

## Part 3: recompute dry run (read-only, after Part 2 is read back)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order hi --dry-run --list <lasting path>/hi-recompute-dry1-<date>.csv`.
**Measured today, BEFORE the clean-up (Mac, same core):**
```
hi: [DRY RUN] 6132 bills checked | unchanged=21478 corrected=1 nulled=0
hi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
hi: [DRY RUN] diff_baseline_id: set=0 changed=1 cleared=0
```
The one corrected document is HB 900 "House Draft 2": it was archived on 11-25 against Introduced, and House Draft 1 was only added on 12-06, so its comparison should now be against House Draft 1 (new baseline House Draft 1). It does not depend on any stale row (the stale HB900 row shares the address of Introduced).
**Expected AFTER the clean-up (ESTIMATED, not measured: I wrote nothing to the replica, so no scratch copy of the cleaned data):** `unchanged` about 10,777 (21,478 minus 10,701), `corrected` 0 to 5 (1 expected), `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`. **Stop and report (do not commit) if** `nulled` is not 0, `not_a_version` or `is_bill_version changed` is not 0, `corrected` is above 5, any traceback, another state named.

## Part 4: the recompute commit (HOLDS for a go note naming Hawaii and the count Part 3 printed)
1. Gates, restore point, repeat dry run identical to Part 3.
2. One run: `PYTHONPATH=<the copy> os-text-extract recompute-diff-order hi --commit --list <lasting path>/hi-recompute-commit-<date>.csv`. Paste the lines, row count and md5.
3. Trial after: `corrected=0 nulled=0`, `is_bill_version changed=0`, `diff_baseline_id` set/changed/cleared 0.
4. Read-back: documents 10,778, flag false 0, errors 0.
Do not leave the gap between Part 2 and Part 4 open long; run no archive in between.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Hawaii stale-document clean-up (dry run, then ONE commit if the dry run reads 10,701 removed), then the Hawaii recompute as in the note"

## Standing statement
This request stays **NOT A GO**. The recompute must **NOT** run before the clean-up is done and read back. Nothing here is covered by an earlier go (Vermont's, or any other state's).

## Not authorized
Any commit without a go naming Hawaii; any other state or `all`; a scrape, re-import, refresh, re-extract, relabel, archive run or people load; S3 deletes; any restart, manifest change, rollout, core pin move, image build; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, `status`, `onboard_jurisdiction`; any value or secret in a reply.

## Rollback
The restore point recorded in each commit part is the last resort and only if Ramon asks. The removed rows are re-creatable by re-archiving (S3 files untouched; each old row's text and hash equal the kept row's). The change lists hold what changed.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Hawaii documents 10,778 and distinct (bill, address) 10,778; no stale row with a current same-address-and-hash copy left (stale=70, all kept as last copy); versions 10,708 and vote counts unchanged; the 4,574 baselines intact; the kept rows' hashes unchanged; `quality_check.py --structural hi`; a recompute trial on the replica reading `corrected` 0 to 5, `nulled=0`; other states' rows unchanged. Then `reply-verified-hi-cleanup-and-recompute` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's); the post-clean-up recompute figures (estimated); what the 31 non-"_PROPOSED" kept papers are; LegBot-side reads beyond api-v3; the next ddp-sync timing override for Hawaii.

Tickets: OPEN-1534, OPEN-668; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
