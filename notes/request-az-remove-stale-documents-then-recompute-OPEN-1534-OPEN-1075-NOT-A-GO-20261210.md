# REQUEST (NOT A GO; Part 1 reads only, Parts 2 and 4 HOLD for Ramon's go): Arizona `remove-stale-documents az`, then `recompute-diff-order az`, on core `d8719e90`. OPEN-1534, OPEN-1075, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. Modelled on the Vermont request (`request-vt-remove-stale-documents-then-recompute-OPEN-1068-OPEN-1491-NOT-A-GO-20261210.md`, commit `e690e769`) and the Hawaii request (`993b5fb8`). Vermont and Hawaii are reported and read back before this one runs (see ORDER). Written by the Onboard New States session.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only dry run, no go needed once Part 0 holds):** `os-text-extract remove-stale-documents az` WITHOUT `--commit`. Paste the exact lines. Stop if they differ from the expected ones.
3. **Part 2 (the clean-up commit; HOLDS for a go note from Ramon naming Arizona):** `remove-stale-documents az --expect 30 --list <file>`, once.
4. **Part 3 (read-only recompute dry run, after Part 2 is read back):** `recompute-diff-order az --dry-run`. Paste the lines. Stop if outside the band.
5. **Part 4 (the recompute commit; HOLDS for a go note naming Arizona and the count Part 3 printed).** Then stop until I post `reply-verified-az-cleanup-and-recompute`.

## Why (plain words)
Arizona holds 9,258 saved documents for 9,228 distinct (bill, address) pairs, and 4,905 versions. **30 documents are stale**: their (version note, date) match no version of their bill. All 30 were created in one minute on 2026-09-10 (05:41 to 05:42 UTC), on 15 bills of the 57th Legislature, 2nd Regular Session (all resolutions and memorials: SCR 1001 to 1006, 1010, 1012 to 1014; SCM 1002, 1003, 1004, 1006, 1007), two rows each (the PDF and the HTML copy of the Senate Engrossed paper).

Cause, read from the data and the scraper history: on 2026-09-10 azleg put the paper's date in the Engrossed name ("Senate Engrossed Version (02/26/2026)"); the archive keyed each paper on its note and saved it a second time. The scraper change **OPEN-430** (scrapers commit `f6f4a8a83`, merged 2026-10-26) stores those names undated again, so the stored versions went back to "Senate Engrossed Version" and the dated rows match no version. (The date of the later rescrape that replaced the versions is inferred; the commit date and the 09-10 creation time are read.) This is **not** the "no objects returned" no-op and **not** the OPEN-1327 session flags: no current Arizona row comes from those; the stale set is only the dated Engrossed names. The 72 documents of the 2027 session (58th, 1st Regular) are all current and untouched.

Measured on the Mac replica today (re-run, not copied):
* documents 9,258; distinct (bill, address) 9,228; versions 4,905; not-a-version flags 16; baselines set 4,577.
* stale rows 30, all dated empty, note shape "(House|Senate|Conference) Engrossed Version (MM/DD/YYYY)" (here all "Senate Engrossed Version (...)").
* **30** stale rows have a current row with the same bill, address and sha256 (the tool's guard): all 30 are removed. **`kept_last_copy=0`, `kept_no_file_hash=0`**. Every removed row has the S3 archive location of the same file the kept row holds.
* The current rows that stay were created 2026-07-28 (HTML) and 2026-08-11 (PDF).
* **Baselines (the one thing to read):** all 30 stale rows carry a stored comparison baseline (they were compared against the paper before them), and **4 current documents** (SCR 1012, three HOUSE - Appropriations - Strike Everything papers, and SCR 1001, one HOUSE - Federalism, Military Affairs & Elections paper) have their baseline pointing at a stale row (ids 203057 and 203060). The tool clears those 4 baselines in the same transaction (core's code: "a comparison taken against a removed row ... clear it"), keeps their stored comparison text, and the recompute after restamps them. So the baselines set fall from 4,577 to **4,543** after Part 2 and return to about 4,547 after Part 4.

## The code (full sha)
**Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`**, from a throwaway copy on `PYTHONPATH` as in the Vermont and Hawaii notes: the production virtualenv's Python, outside the host's own core checkout. Prove it (paste the lines): the copy's commit equals the full sha; `openstates.__file__` points at the copy; `os-text-extract remove-stale-documents --help` and `recompute-diff-order --help` run from that copy. (Core fork main is newer, `8c745432`; the commands here are the ones in `d8719e90`, as in the Vermont and Hawaii notes.)

## Gates (before Part 1, again before Part 2 and before Part 4)
* Nothing in flight for Arizona: no scrape, archive, load, recompute or ddp-sync job in the last 10 to 12 minutes. **Arizona's scrape: weekly floor, Wednesday 12:00 UTC** (ddp-sync `openstates_scrape.timing`, origin/main; the manifest allows dynamic cadence to raise it to nightly, so read ddp-sync's current tempo for Arizona; the next Wednesday start is 2026-12-16 12:00 UTC); its archive and LegBot run straight after. Not from the scrape start until the archive ends (about 5 hours measured for the weekly states), and not while a manual Arizona trigger is running (409 means a run is going).
* **Parts 2 and 4 only:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time); a repeat dry run just before reads the same numbers; keep the change list (mode 600) and a mode-600 backup copy of the 30 rows and the 4 baselines.

## Part 0: baselines (read-only SQL; paste the rows; mine, measured on the Mac replica, are in the comments)
```sql
-- documents (Mac: 9258), distinct (bill, address) (Mac: 9228), not-a-version 16, baselines set 4577
select count(*) as documents,
       count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:az/government';
-- versions (Mac: 4905)
select count(*) as versions from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:az/government';
-- stale by the tool's rule (Mac: 30)
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:az/government') x;
```
Arizona may have taken new documents since my read. **If documents or stale differ from mine, run Part 1 and report; do not assume the expected line.** Stop (no Part 2) if the dry run's `removed` is not 30.

## Part 1: dry run of the clean-up (read-only)
`PYTHONPATH=<the copy> os-text-extract remove-stale-documents az` (no `--commit`).
**Expected (Mac dry run, same core, today):**
```
az: [DRY RUN] documents=9258 stale=30 removed=30 kept_last_copy=0 kept_no_file_hash=0
  after: documents=9228 distinct (bill, address)=9228 removed_versions=30
```
**Stop and report (do not commit; do not guess why) if any number differs, the output names another state, or there is a traceback.** The command removes only rows whose note and date match no current version AND where a current row has the same address and sha256; it re-plans inside one transaction and aborts if anything changed; it writes database rows only: **S3 files are untouched** (core's docstring: "The files themselves are untouched ... the archive copy in S3 stays where it is"; the code issues no S3 call).

## Part 2: the clean-up commit (HOLDS for a go note naming Arizona)
1. Gates, restore point, repeat dry run identical to Part 1.
2. One run, all-or-nothing, never retried with another number: `PYTHONPATH=<the copy> os-text-extract remove-stale-documents az --expect 30 --list <lasting path>/az-remove-stale-<date>.csv`. Paste the committed line, the list's row count (30 plus header) and md5, start and end times.
3. Read-back (the Part 0 SQL again): **documents 9,228; distinct (bill, address) 9,228; versions 4,905; not-a-version flags still 16; baselines set 4,543** (4,577 minus the 30 removed rows, minus the 4 cleared). A repeat dry run reads `stale=0 removed=0`.
4. Risks (say so to Ramon): the removed rows are the old copies of papers the current rows still hold (same file, same hash); nothing is lost and nothing a reader sees changes. Arizona LegBot is ON (`legbot_replica` true): LegBot reads versions through api-v3, which serves only the current rows (`api/bills.py` matches on bill, note, date, address; the dated rows never match), so no LegBot artifact or api-v3 answer changes; I did not read ddp-sync's LegBot code for Arizona, so this part is from api-v3 only. The 4 current comparisons lose their baseline pointer until Part 4 (their comparison text stays). The search projection (`api/search_projection.py`) walks every row, so its Arizona document rows fall from 9,258 to 9,228.

## Part 3: recompute dry run (read-only, after Part 2 is read back)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order az --dry-run --list <lasting path>/az-recompute-dry1-<date>.csv`.
**Measured today, BEFORE the clean-up (Mac, same core `d8719e90`, which is "main" for this command; list is empty, 0 documents):**
```
az: [DRY RUN] 2226 bills checked | unchanged=9258 corrected=0 nulled=0
az: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=16
az: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0
```
(Core PR #284, the pin that makes recompute ignore stale-key documents for every state, measured on this same data: `corrected=0 nulled=30`. The 30 match the 30 stale rows (my reading, not separately measured): with them gone the clean-up changes this reading, see below.)
**Expected AFTER the clean-up (ESTIMATED, not measured: I wrote nothing to the replica, so no scratch copy of the cleaned data):** `unchanged` about 9,224 to 9,228, `corrected=0`, `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=16`, `diff_baseline_id set=4 changed=0 cleared=0` (the 4 cleared baselines restamped). **Stop and report (do not commit) if** `nulled` is not 0, `corrected` is above 5, `not_a_version` or `is_bill_version changed` differs from 16 / 0, `set` is above 4, any traceback, another state named.

## Part 4: the recompute commit (HOLDS for a go note naming Arizona and the count Part 3 printed)
1. Gates, restore point, repeat dry run identical to Part 3.
2. One run: `PYTHONPATH=<the copy> os-text-extract recompute-diff-order az --commit --list <lasting path>/az-recompute-commit-<date>.csv`. Paste the lines, row count and md5.
3. Trial after: `corrected=0 nulled=0`, `is_bill_version changed=0`, `diff_baseline_id` set/changed/cleared 0.
4. Read-back: documents 9,228, not-a-version flags 16, baselines set about 4,547, errors 0.
Do not leave the gap between Part 2 and Part 4 open long; run no archive in between.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Arizona stale-document clean-up (dry run, then ONE commit if the dry run reads 30 removed), then the Arizona recompute as in the note"

## Standing statement
This request stays **NOT A GO**. The recompute must **NOT** run before the clean-up is done and read back. Nothing here is covered by an earlier go (Vermont's, Hawaii's, or any other state's).

## Not authorized
Any commit without a go naming Arizona; any other state or `all`; a scrape, re-import, refresh, re-extract, relabel, archive run or people load; S3 deletes; any restart, manifest change, rollout, core pin move, image build; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, `status`, `onboard_jurisdiction`; any value or secret in a reply.

## Rollback
The restore point recorded in each commit part is the last resort and only if Ramon asks. The removed rows are re-creatable by re-archiving (S3 files untouched; each old row's text and hash equal the kept row's). The change lists hold what changed, including the 4 old baselines.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Arizona documents 9,228 and distinct (bill, address) 9,228; stale 0; versions 4,905 and vote counts unchanged; the kept rows' hashes unchanged; the 4 current comparisons' text unchanged; `quality_check.py --structural az`; a recompute trial on the replica reading `corrected` 0, `nulled=0`; other states' rows unchanged. Then `reply-verified-az-cleanup-and-recompute` (not a go).

## ORDER
After Vermont (`e690e769`) and Hawaii (`993b5fb8`) are reported and read back. Arizona is 5th in Ramon's order: Hawaii, Alabama [no-op], Maryland [no-op], Nevada [no-op], Arizona, Iowa, Michigan, Massachusetts. Iowa's text refresh and recompute (go note `d9b22ad2`) is separate and does not touch Arizona.

## Not verified
Production's own numbers (mine are the Mac replica's); the post-clean-up recompute figures (estimated); the exact date of the rescrape that dropped the dated names (inferred from OPEN-430's merge date); LegBot-side reads beyond api-v3; the current ddp-sync tempo for Arizona (the timing file says weekly floor, dynamic cadence may raise it).

Tickets: OPEN-1534, OPEN-1075; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
