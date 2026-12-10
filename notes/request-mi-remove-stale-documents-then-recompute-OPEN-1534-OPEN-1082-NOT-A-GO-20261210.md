# REQUEST (NOT A GO; Part 1 reads only, Parts 2 and 4 HOLD for Ramon's go): Michigan `remove-stale-documents mi` (ONE row), then `recompute-diff-order mi`, on core `d8719e90`. OPEN-1534, OPEN-1082, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. Modelled on the Vermont request (`e690e769`) and the Hawaii request (`993b5fb8`); the Arizona request (`e8d4ca6b`) has the same shape. Vermont and Hawaii are reported and read back before this one runs (see ORDER). Written by the Onboard New States session.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only dry run, no go needed once Part 0 holds):** `os-text-extract remove-stale-documents mi` WITHOUT `--commit`. Paste the exact lines. Stop if they differ from the expected ones.
3. **Part 2 (the clean-up commit; HOLDS for a go note from Ramon naming Michigan):** `remove-stale-documents mi --expect 1 --list <file>`, once.
4. **Part 3 (read-only recompute dry run, after Part 2 is read back):** `recompute-diff-order mi --dry-run`. Paste the lines. Stop if outside the band.
5. **Part 4 (the recompute commit; HOLDS for a go note naming Michigan and the count Part 3 printed).** Then stop until I post `reply-verified-mi-cleanup-and-recompute`.

## Why (plain words)
Michigan holds 15,129 saved documents for 15,127 distinct (bill, address) pairs, and 8,535 versions. **29 documents are stale** (their version note and date match no version of their bill), but **only 1 is removable**; the other 28 are kept as the last copy and the tool will not touch them.

* **The 1 removable row:** HB 4065, note "Substitute" (document id 91788, created 2026-08-07). The current row for the same file (same address, same sha256) is "Substitute (H-1)" (id 276190, created 2026-11-23 14:39 UTC): the paper's note changed when the next archive ran on 2026-11-23. I did not identify which code change renamed it (not verified; the Michigan scraper's log shows no naming change between those dates, so the rename may come from core). It has a stored comparison baseline (the HB 4065 Introduced paper), and **one current document, "Substitute (H-1)" (id 91789), has its baseline pointing at it**; the tool clears that pointer in the same transaction and the recompute restamps it. Both papers hold the same text (same hash), so no comparison text changes.
* **The 28 kept rows (`kept_last_copy=28`):** "House Enrolled Bill" (12) and "Senate Enrolled Bill" (14) rows created 2026-09-14 to 2026-09-27, and "Public Act" (2, HB 4805) created 2026-08-27. Their file address has no current row at all: the bill's current versions no longer list that enrolled paper (for example SB 22 lists Introduced, As Passed by the Senate, As Passed by the House, Public Act, no Enrolled Bill). They stay as the only saved copy; 27 of the 29 stale rows are the baseline of another document's stored comparison.

Measured on the Mac replica today (re-run, not copied):
* documents 15,129; distinct (bill, address) 15,127; versions 8,535; not-a-version flags 0; baselines set 5,187.
* stale 29; removed 1; kept_last_copy 28; kept_no_file_hash 0. **After the clean-up:** documents 15,128, distinct (bill, address) 15,127.
* Baselines after Part 2: 5,185 (5,187 minus the removed row's own baseline, minus the 1 cleared).

## The code (full sha)
**Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`**, from a throwaway copy on `PYTHONPATH` as in the Vermont and Hawaii notes: the production virtualenv's Python, outside the host's own core checkout. Prove it (paste the lines): the copy's commit equals the full sha; `openstates.__file__` points at the copy; `os-text-extract remove-stale-documents --help` and `recompute-diff-order --help` run from that copy. (Core fork main is newer, `8c745432`; the commands here are the ones in `d8719e90`.)

## Gates (before Part 1, again before Part 2 and before Part 4)
* Nothing in flight for Michigan: no scrape, archive, load, recompute or ddp-sync job in the last 10 to 12 minutes. **Do not run Part 2 or Part 4 while a Michigan scrape, load or archive is running.** Ramon's go for ONE Michigan scrape now exists (ddp-sync note `1e5edd2`), but the last prod report (`bd69266`) says it is NOT started (its WAF cookie was last written 2026-09-03; SYNC-260, OPEN-1082). If it starts before this runs, wait for its archive to end. Michigan's regular run is weekly, **Sunday 02:00 UTC** (ddp-sync `openstates_scrape.timing`, origin/main), plus its archive straight after (about 5 hours): not Sunday 02:00 to 07:00 UTC, and not while a manual trigger is running (409 means a run is going).
* **Parts 2 and 4 only:** record "now" (UTC) as the restore point (the host cannot read the RDS latest restorable time); a repeat dry run just before reads the same numbers; keep the change list (mode 600) and a mode-600 backup copy of the row and the baseline.

## Part 0: baselines (read-only SQL; paste the rows; mine, measured on the Mac replica, are in the comments)
```sql
-- documents (Mac: 15129), distinct (bill, address) (Mac: 15127), not-a-version 0, baselines set 5187
select count(*) as documents,
       count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government';
-- versions (Mac: 8535)
select count(*) as versions from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government';
-- stale by the tool's rule (Mac: 29; of which removable: 1)
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government') x;
```
Michigan may have taken new documents since my read. **If documents or stale differ from mine, run Part 1 and report; do not assume the expected line.** Stop (no Part 2) if the dry run's `removed` is not 1.

## Part 1: dry run of the clean-up (read-only)
`PYTHONPATH=<the copy> os-text-extract remove-stale-documents mi` (no `--commit`).
**Expected (Mac dry run, same core, today):**
```
mi: [DRY RUN] documents=15129 stale=29 removed=1 kept_last_copy=28 kept_no_file_hash=0
  after: documents=15128 distinct (bill, address)=15127 removed_versions=1
```
**Stop and report (do not commit; do not guess why) if any number differs, the output names another state, or there is a traceback.** The command removes only rows whose note and date match no current version AND where a current row has the same address and sha256; it re-plans inside one transaction and aborts if anything changed; it writes database rows only: **S3 files are untouched** (core's docstring: "The files themselves are untouched ... the archive copy in S3 stays where it is"; the code issues no S3 call).

## Part 2: the clean-up commit (HOLDS for a go note naming Michigan)
1. Gates, restore point, repeat dry run identical to Part 1.
2. One run, all-or-nothing, never retried with another number: `PYTHONPATH=<the copy> os-text-extract remove-stale-documents mi --expect 1 --list <lasting path>/mi-remove-stale-<date>.csv`. Paste the committed line, the list's row count (1 plus header) and md5, start and end times.
3. Read-back (the Part 0 SQL again): **documents 15,128; distinct (bill, address) 15,127; versions 8,535; not-a-version flags 0; baselines set 5,185**. A repeat dry run reads `stale=28 removed=0 kept_last_copy=28`.
4. Risks (say so to Ramon): the removed row is the old copy of a paper the current row still holds (same file, same hash); nothing is lost and nothing a reader sees changes. Michigan LegBot is ON (`legbot_replica` true): LegBot reads versions through api-v3, which serves only the current rows (`api/bills.py` matches on bill, note, date, address; the old row never matches), so no LegBot artifact or api-v3 answer changes from Part 2; I did not read ddp-sync's LegBot code for Michigan, so this part is from api-v3 only. One current comparison ("Substitute (H-1)" on HB 4065) loses its baseline pointer until Part 4. The search projection walks every row, so its Michigan document rows fall from 15,129 to 15,128.

## Part 3: recompute dry run (read-only, after Part 2 is read back)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order mi --dry-run --list <lasting path>/mi-recompute-dry1-<date>.csv`.
**Measured today, BEFORE the clean-up (Mac, same core `d8719e90`, which is "main" for this command; list 1,024 documents):**
```
mi: [DRY RUN] 4381 bills checked | unchanged=14210 corrected=919 nulled=0
mi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
mi: [DRY RUN] diff_baseline_id: set=914 changed=110 cleared=0
```
**This recompute is much bigger than the clean-up and is not caused by it.** Read from the dry-run list: of the 919 "corrected", **914 are documents that have no stored comparison yet** (new: for example House Adopted Resolution papers, PDF and HTML) and **5 are real corrections** (House Concurred Bill x2, Senate Concurred Bill x2, Senate Enrolled Resolution x1); the 110 baseline changes are 105 unchanged-text restamps and the 5 corrections. All 1,024 are in session 2025-2026. Core PR #284's lineage (which ignores stale-key documents) reads `corrected=946 nulled=29` on the same data, (26 of the 28 kept stale rows are the baseline of another document's comparison, 27 of the 29 counting the removable one). **That nulling is not part of core `d8719e90`'s recompute, and the clean-up does not remove those 28**; so with this core pin the Michigan recompute reads the same big band before and after the clean-up. Ramon: the 914 new comparisons add comparison text that LegBot and api-v3 will serve for those papers; that is a visible change, not a tidy-up.
**Expected AFTER the clean-up (ESTIMATED, not measured: I wrote nothing to the replica, so no scratch copy of the cleaned data):** `unchanged` about 14,209, `corrected` 919 to 921 (919 plus at most the one HB 4065 comparison whose baseline was cleared), `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set` 914 to 916, `changed` about 110, `cleared=0`. **Stop and report (do not commit) if** `nulled` is not 0, `corrected` is outside 915 to 930, `not_a_version` or `is_bill_version changed` is not 0, `set` is above 920, any traceback, another state named.

## Part 4: the recompute commit (HOLDS for a go note naming Michigan and the count Part 3 printed)
1. Gates (no Michigan scrape or archive running or due), restore point, repeat dry run identical to Part 3.
2. One run: `PYTHONPATH=<the copy> os-text-extract recompute-diff-order mi --commit --list <lasting path>/mi-recompute-commit-<date>.csv`. Paste the lines, row count and md5.
3. Trial after: `corrected=0 nulled=0`, `is_bill_version changed=0`, `diff_baseline_id` set/changed/cleared 0.
4. Read-back: documents 15,128, not-a-version flags 0, baselines set about 6,100 (5,185 plus the new ones), errors 0.
Do not leave the gap between Part 2 and Part 4 open long; run no archive or Michigan scrape in between.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Michigan stale-document clean-up (dry run, then ONE commit if the dry run reads 1 removed), then the Michigan recompute as in the note"

## Standing statement
This request stays **NOT A GO**. The recompute must **NOT** run before the clean-up is done and read back. Nothing here is covered by an earlier go (Vermont's, Hawaii's, the Michigan scrape go `1e5edd2`, or any other).

## Not authorized
Any commit without a go naming Michigan; any other state or `all`; a scrape, re-import, refresh, re-extract, relabel, archive run or people load; S3 deletes; any cookie minting or publish; any restart, manifest change, rollout, core pin move, image build; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, `status`, `onboard_jurisdiction`; any value or secret in a reply.

## Rollback
The restore point recorded in each commit part is the last resort and only if Ramon asks. The removed row is re-creatable by re-archiving (S3 file untouched; the old row's hash equals the kept row's). The change lists hold what changed, including the old baseline.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Michigan documents 15,128 and distinct (bill, address) 15,127; stale 28 (all kept as last copy); versions 8,535 and vote counts unchanged; the 28 kept rows unchanged; `quality_check.py --structural mi`; a recompute trial on the replica reading `corrected=0 nulled=0` after Part 4; other states' rows unchanged. Then `reply-verified-mi-cleanup-and-recompute` (not a go).

## ORDER
After Vermont (`e690e769`) and Hawaii (`993b5fb8`) are reported and read back. Michigan is 7th in Ramon's order: Hawaii, Alabama [no-op], Maryland [no-op], Nevada [no-op], Arizona, Iowa [no-op: nothing removable], Michigan, Massachusetts. It must not overlap Michigan's own scrape and archive.

## Not verified
Production's own numbers (mine are the Mac replica's); the post-clean-up recompute figures (estimated); which code change renamed the HB 4065 paper; whether the Michigan scrape under go `1e5edd2` has started since the last prod report; LegBot-side reads beyond api-v3; why the enrolled papers left the versions list (the 28 stay either way).

Tickets: OPEN-1534, OPEN-1082; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
