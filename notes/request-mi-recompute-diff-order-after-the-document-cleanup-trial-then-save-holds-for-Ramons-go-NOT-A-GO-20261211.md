# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Michigan `recompute-diff-order mi` after the document clean-up, trial then save, core `50e7a6a8`. OPEN-1082, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted. The Michigan clean-up (go `8598cea`, 1 removed) is done and read back (`reply-verified-hi-az-mi-document-cleanups-read-back-equal-prod-and-recompute-trials-measured-NOT-A-GO-20261211.md`). Shape follows the Ohio request (`d319ef11`, `de2b0823`) and the New Jersey and Connecticut trial-then-save notes. Michigan is third of three (Hawaii, Arizona, Michigan); one state at a time.

**Ramon's earlier approval, and what it does and does not cover.** My brief says Ramon already approved Michigan's recompute after the clean-up with 914 new comparisons, 5 corrections and 105 restamps. I searched this branch's `go-` notes and OPEN-1082's comments and **found no note carrying that approval, so I cannot quote a source id**; the only places I find those three numbers are my own request `0a7f3949` (which says the recompute "needs its own go") and OPEN-1082 comment 31121 (same). The 12-11 clean-up go (`8598cea`) says "NOT approved: any recompute". So I treat Michigan as needing Ramon's own words in the prod session for the save, like the other two. If an earlier approval exists, it was given for different numbers than today's trial (see below), so it still needs his words on these.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below).
2. **Part 1 (read-only trial, no go needed once Part 0 holds):** `recompute-diff-order mi --dry-run --list <new file>`, twice. Paste the exact lines and the list's row count and md5. Stop if they are outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming Michigan and the numbers Part 1 printed):** `recompute-diff-order mi --commit --list <new file>`, once, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (all zero), then one report note, then stop until I post `reply-verified`.

## Why (plain words), and what a reader will see
Michigan has 1,025 documents whose stored comparison or comparison pointer is missing or stale (all in session 2025-2026). Measured today, after the clean-up, they are:
* **914 new comparisons**: documents with no stored comparison yet (for example House Adopted Resolution papers, PDF and HTML). The save adds comparison text that api-v3 and LegBot will then serve for those papers. **This is a visible change, not a tidy-up.**
* **6 corrections** (5 earlier ones plus 1 new from the clean-up): HB 4805 "House Concurred Bill" (PDF and HTML) and SB 947 "Senate Concurred Bill" (PDF and HTML), each now compared against its Enrolled paper; SR 61 "Senate Enrolled Resolution" against "Senate Adopted Resolution"; and HB 4065 "Substitute (H-1)", which lost its pointer to the removed "Substitute" row in the clean-up (same text, same hash) and is compared against "House Introduced Bill".
* **105 restamps**: documents whose comparison text stays; only the pointer to the paper it was made against is written (counted "unchanged" in the list).

## The code (Route B: a throwaway export, no restart, no change to the host's own core)
**Core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc`**: `git archive 50e7a6a86031a0a7ce91d58af7cd8ec351e037fc openstates` from the DDP core fork into an empty scratch folder; run with `PYTHONPATH=<that folder>` and the production virtualenv's Python. Prove it (paste the lines): `python -c "import openstates; print(openstates.__file__)"` prints the export's path; `md5sum <export>/openstates/cli/text_extract.py` prints **`bb78423d80ea31c9f82842be49116ad2`** (my export of that commit). The trial below ran on exactly this export. Every write in `recompute-diff-order` sits under `if commit` (read in this export); a dry run writes only the change list you name. This pin does **not** contain core #284 (the nulling of comparisons against stale-key documents): that is why `nulled=0` below.

## Gates (before Part 1, again before Part 2)
* Nothing in flight for Michigan: no scrape, archive, load, clean-up, recompute or ddp-sync job in the last 10 to 12 minutes. **Do not run Part 2 while a Michigan scrape, load or archive is running.** Ramon's go for ONE Michigan scrape exists (ddp-sync note `1e5edd2`); the last prod report I have (`bd69266`) says it had not started (its WAF cookie was last written 2026-09-03; SYNC-260, OPEN-1082). If it starts before this runs, wait for its archive to end. Michigan's regular run is weekly, **Sunday 02:00 UTC**, plus its archive straight after (about 5 hours): not Sunday 02:00 to 07:00 UTC, and not while a manual trigger is running (409 means a run is going). Run no archive or Michigan scrape between Part 1 and Part 2.
* **Part 2 only:** record "now" (UTC) as the restore point; a mode-600 backup of the diff columns (`diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`) of Michigan's documents (15,128 rows) before the write; a repeat dry run just before reads inside the band.

## Part 0: baselines (read-only; paste the rows; mine are the Mac replica's, equal to your clean-up report)
```sql
-- documents (Mac: 15128), distinct (bill, address) (15127), not-a-version (0), baselines set (5185)
select count(*) as documents, count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government';
-- stale by the tool's rule (Mac: 28, all kept as last copy)
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government') x;
```
**If documents differ from 15,128 (a Michigan scrape may have added some), run Part 1 and report; do not assume the expected lines.**

## Part 1: the trial (read-only)
`PYTHONPATH=<export> os-text-extract recompute-diff-order mi --dry-run --list <lasting path>/mi-recompute-trial1-<date>.csv`, then the same with `...trial2...` (the two must read identically).
**Expected (MEASURED on the Mac replica after your clean-up, 12-11 02:55 UTC, this export, run twice, identical):**
```
mi: [DRY RUN] 4381 bills checked | unchanged=14208 corrected=920 nulled=0
mi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
mi: [DRY RUN] diff_baseline_id: set=915 changed=110 cleared=0
  change list: <path> (1025 documents)
```
My list's md5 (same on both runs): `cb3e5c27d439f32735c9449430ccb16b`; by kind: 914 `new`, 105 `unchanged`, 6 `corrected` (it holds Mac document ids; compare counts by kind, not the md5). Before the clean-up the same data read `corrected=919 set=914 changed=110`: the difference is the one HB 4065 row.
**Band for a save: `corrected` 915 to 925 (920 expected), `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set` 913 to 920 (915 expected), `changed` 105 to 115 (110 expected), `cleared=0`. STOP and report, do not save, if:** `nulled` is above 0; `corrected` is outside 915 to 925; `set` is above 920; `changed` is above 115; any `is_bill_version` figure is above 0; `cleared` is above 0; the two trials differ; the list has other than 1,020 to 1,030 rows; the output names another state; a traceback; `openstates.__file__` or the md5 line is not as stated.

## Part 2: the save (HOLDS for a go note; it needs Ramon's own words in the prod session)
1. Gates; restore point "now"; mode-600 backup of the diff columns; fresh trial identical to Part 1 and inside the band.
2. One run: `PYTHONPATH=<export> os-text-extract recompute-diff-order mi --commit --list <lasting path>/mi-recompute-commit-<date>.csv`. Paste the lines, the list's row count (header plus rows) and md5, start and end times.
3. **A second dry run right after must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.
4. Read-back: documents 15,128; not-a-version flags 0; **baselines set 6,100** (5,185 plus 915); errors 0.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Michigan recompute-diff-order save as in the note: ONE commit, only if a fresh trial reads corrected 920 (inside 915 to 925), set 915, nulled 0; it adds 914 new comparisons"

## Standing statement
This request stays **NOT A GO** until a `go-` note carries Ramon's own words quoting the Michigan trial numbers. A go for another state, for the clean-up, or for the Michigan scrape covers none of it.

## Not authorized
Any commit without a go naming Michigan and these numbers; any other state or `all`; a relabel, a refresh or re-extract, a scrape (the one-off Michigan scrape under `1e5edd2` is separate), archive or people load; any cookie minting or publish; LegBot; Voatz; switch-on; `replica_routing`; manifest, restart or rollout; core #284 or any core pin move; a clean-up run; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any value or secret in a reply.

## Rollback
The restore point recorded in Part 2 is the last resort, only if Ramon asks. The change list records the old baseline and comparison pointer of every changed document; the mode-600 backup holds the diff columns of all 15,128 rows.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Michigan documents 15,128; baselines 6,100; the 914 new documents each with a stored comparison; the 6 corrections now against the papers named above; the 105 restamped comparison texts byte-equal (counted by hash); stale 28 (the kept rows untouched); versions 8,535; `quality_check.py --structural mi`; a repeat trial reading all zero; other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which matched your clean-up report); the host's ids; the source of any earlier Ramon approval for this recompute (not found); whether the Michigan one-off scrape has started; how core #284 would read on these 28 kept rows (not measured here).

Tickets: OPEN-1082, OPEN-1534; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
