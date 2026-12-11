# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): New Hampshire `recompute-diff-order nh` on core `33730c11`, trial then save. OPEN-1573, OPEN-1030, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go is stated or quoted for this recompute, and no go exists for the core release it follows. This is the separate request that my core-release note `0300d7c2` announced ("New Hampshire's comparison recompute ... its own request and Ramon's own acceptance"). Same shape as the Michigan, Iowa, Massachusetts and Colorado requests (`b3b05498`, `a57e15da`, `2f1fdfca`, `6689e087`). **The Kansas relabel is NOT part of this**: it waits for the scrapers image and is its own later request. Nothing else is in this note.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines (SQL below) and paste the rows. **Do not run Part 1 or Part 2 until the core release in `0300d7c2` is done and read back** (api-v3 and ddp-sync both on `33730c11`).
2. **Part 1 (read-only trial; no go needed once Part 0 holds):** `os-text-extract recompute-diff-order nh --dry-run --list <new file>` twice; paste the exact lines, each list's row count and md5. STOP if outside the band.
3. **Part 2 (the save; HOLDS for a go note carrying Ramon's own words naming New Hampshire and the numbers Part 1 printed):** ONE `recompute-diff-order nh --commit --list <new file>`, only if a fresh trial just before reads inside the band.
4. **After it:** a second dry run (must read all 0), the read-back (Part 3), one report note, then STOP until I post `reply-verified`.

## Why a stage change moves comparisons (plain words)
A comparison ("what changed since the previous version") is stored per document, and "previous version" is decided by version order: stage first, then the name's ordinal. Before core `33730c11`, New Hampshire's note "Version adopted by both bodies" (320 versions, one per bill on 320 bills) had **no stage ("unknown")**, and a version with no stage is left out of the order: it is no comparison itself and nobody's baseline. So today its paper has no comparison, and the CHAPTERED FINAL VERSION is compared with whatever came before it (an "As Amended" paper or Introduced). Under #292 the note reads as **final passage**, between the amended papers and the chaptered text. The recompute therefore:
* gives each of the 320 "Version adopted by both bodies" papers a comparison, against the previous amended or Introduced paper (**new**; nothing stored today); and
* makes the 300 CHAPTERED FINAL VERSION papers compare against "Version adopted by both bodies" instead of the paper before it (**baseline moves**; for 100 of them the comparison text changes, for 200 the text is the same because the adopted paper is word for word the one before it, and only the stored baseline pointer moves).
The stage change itself is read-time and needs nothing stored (`0300d7c2`); only these stored comparisons are affected. Reader-visible effect: LegBot change summaries and api-v3's comparison for those bills.

## The code (Route B, as in `04de9635` and `6eaff803`: a throwaway export, no restart)
**Core `33730c11fe0c8d3857e3c61353141cff7fe9af0d`**, live on api-v3 and ddp-sync **only after** the release in `0300d7c2` (that is Part 0's first gate; if the release is not done, STOP: a recompute run before ddp-sync is on the same core would be re-stamped differently by the next New Hampshire archive). Use the host's live core after proving it, or `git archive 33730c11fe0c8d3857e3c61353141cff7fe9af0d openstates` from the DDP core fork into an EMPTY scratch folder with `PYTHONPATH=<that folder>`. Prove it and paste: `python -c "import openstates; print(openstates.__file__)"` and `md5sum <folder>/openstates/cli/text_extract.py` = **`5fd2929779cd43c299bac138b16a1fda`** (the same file as on `1a1f080d`: this release does not touch it; the New Hampshire change is `ddp_states/nh.py`, which must be in the export: `grep -c "Version adopted by both bodies" <folder>/openstates/ddp_states/nh.py` prints 2 or more). Never run it on an older core (an older core would treat the note as unstaged and null nothing but also build none of this). Every write in the command sits under `if commit`; a dry run writes only the list file you name.

## Part 0: gates and baselines (read-only)
* **G1 code:** the core release is done: api-v3 and ddp-sync containers both report `33730c11` (`check-core-pin-drift.py` as in `0300d7c2`); the export proves as above.
* **G2 nothing in flight for New Hampshire:** no scrape, archive, load, load-only, people load, relabel, recompute or ddp-sync job for New Hampshire in the last 10 to 12 minutes; no ddp-sync restart in progress. New Hampshire has no `timing` entry in ddp-sync, so by default it runs on the **Sunday 02:00 UTC** weekly floor, plus its archive straight after: not Sunday 02:00 to about 07:00 UTC; not within 20 minutes of the nightlies (WA 02:30, USA 03:00, PA 04:00); not the broker chain 05:00 to about 07:10. A New Hampshire scrape or archive between the trial and the save moves these counts: run the fresh trial again right before the save, and run none between Part 1 and Part 2.
* **G3 restore point:** record "now" (UTC) (you cannot read the RDS latest restorable time).
* **G4 baselines (Mac replica, 14:00 UTC today; yours should match, a difference means a load happened: run Part 1 and report, do not assume the lines below):**
```sql
select count(*) as documents,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set,
       count(*) filter (where d.diff_from_previous_version is not null) as comparisons_stored,
       count(*) filter (where d.diff_from_previous_version is not null and d.diff_from_previous_version <> '') as comparisons_with_text
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nh/government';
```
Expected: **documents 2,344, not_a_version 0, baseline_set 869, comparisons_stored 869, comparisons_with_text 868.** Also the whole-table document total (`select count(*) from ddp_bill_version_document`; Mac 425,918) and the fingerprint (count and md5 of ids, `diff_baseline_id`, `diff_from_previous_version` hash) of every OTHER state's rows, kept for Part 3. (Production's New Hampshire is 2,344 documents after the load-only `51127ea9`; the Mac equals it.)

## Part 1: the trial (read-only), twice
`PYTHONPATH=<export> os-text-extract recompute-diff-order nh --dry-run --list <lasting path>/nh-recompute-trial1-20261211.csv`, then the same with `trial2`; the two must read identically.
Two fresh runs on the Mac, 14:00:07 and 14:00:11 UTC today, identical; list md5 **`ee572c40388046933b0f57b0b7f9a4a1`** on both (Mac document ids: compare counts by kind, not the md5). The list has 620 rows: 320 `new` (all "Version adopted by both bodies", one per bill, 320 bills), 100 `corrected` and 200 `unchanged` (all CHAPTERED FINAL VERSION; "unchanged" = same comparison text, new baseline pointer). **Expected (MEASURED, core `33730c11`; the same command on live core `1a1f080d` prints `corrected=0 ... set=0 changed=0 cleared=0`, 0 documents):**
```
nh: [DRY RUN] 1155 bills checked | unchanged=1924 corrected=420 nulled=0
nh: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
nh: [DRY RUN] diff_baseline_id: set=320 changed=300 cleared=0
  change list: <file> (620 documents)
```
**Band for a save, with its reasoning.** The numbers are one-to-one with the data: 320 bills hold the note, so `set` is 320 and `corrected` is 320 (new) plus the chaptered papers whose text changes (100). The only things that move them are a New Hampshire scrape or load adding or removing a bill with this note. So: **`corrected` 410 to 430 (420), `nulled` exactly 0, `is_bill_version` `set=0 changed=0 not_a_version=0`, `diff_baseline_id` `set` 315 to 325 (320), `changed` 295 to 305 (300), `cleared` exactly 0; list 610 to 630 rows. STOP and report, do not save, if:** `nulled` or `cleared` above 0 (nothing should lose a comparison; New Hampshire has no stale-key documents); `is_bill_version` above 0; anything outside the band; the two trials differ; the output names another state; a traceback; `openstates.__file__` or the md5 is not as stated; the baselines differ from G4 without an explanation (a load happened).

## What the new comparisons say (MEASURED on the Mac replica with core `33730c11`; for Ramon to judge)
Counts over all 420 text changes: of the **320 new** comparisons on "Version adopted by both bodies", **216 are empty (zero changed lines: the adopted paper is word for word the paper before it)** and **104 have text (10 to 233 changed lines; median 24; 49 have 20 or fewer; 2 have 10 or fewer; the largest is HB 1300 at 233 lines)**. The **100 corrected chaptered** comparisons run 19 to 1,184 lines (median 104); against what they say today: 34 get shorter, 39 the same length, 27 longer. Each line count is the whole stored comparison (a unified diff with its header and context lines).
| Bill (session 2026) | Paper | Stored today (lines) | After the save (lines) | What it says |
|---|---|---|---|---|
| **HB 1030** | Version adopted by both bodies | none | **empty (0 lines)** | identical (522 characters) to "As Amended by the Senate": no change; baseline = As Amended by the Senate |
| **HB 1030** | CHAPTERED FINAL VERSION | 15 | 15, same text | only its baseline pointer moves from "As Amended by the Senate" to the adopted paper (they are the same text) |
| **HB 1097** | Version adopted by both bodies | none | **empty (0 lines)** | identical (938 characters) to "As Amended by the House": no change |
| **HB 1089** | Version adopted by both bodies | none | **17** | against "Introduced": the adopted text differs from Introduced in the rule-making wording (for example a removed "The department shall adopt rules pursuant to RSA 541-A ..." line; 11 real changed lines in an independent difflib check) |
| **HB 1089** | CHAPTERED FINAL VERSION | 17 | **19** | against the adopted paper, not Introduced: renumbering and the chaptered heading (15 real changed lines) |
| **HB 1837** | Version adopted by both bodies | none | **13** | against "As Amended by the House": the "3 Public and Congregate Mooring Fields" paragraph is reworded (4 real changed lines) |
| **HB 1837** | CHAPTERED FINAL VERSION | 84 | **84** (text differs) | section numbers become chaptered form: `-1 Penalties. Amend RSA 270:18` -> `+99:1 Penalties. Amend RSA 270:18` and the like (68 real changed lines) |
| **HB 1515** | Version adopted by both bodies | none | **31** | against "As Amended by the House": the title banner changes from "AS AMENDED BY THE HOUSE" to "VERSION ADOPTED BY BOTH BODIES", the docket line and a few clauses (8 real changed lines) |
| **HB 1515** | CHAPTERED FINAL VERSION | 107 | **107** (text differs) | banner "VERSION ADOPTED BY BOTH BODIES" -> "CHAPTER 86 ... FINAL VERSION", then the chaptered edits (86 real changed lines) |
Sample of what a stored line looks like after the save (HB 1515, adopted paper): `-    HB 1515-FN - AS AMENDED BY THE HOUSE` / `+    HB 1515-FN - VERSION ADOPTED BY BOTH BODIES`; (HB 1837, chaptered): `-1 Penalties. Amend RSA 270:18 to read as follows:` / `+99:1 Penalties. Amend RSA 270:18 to read as follows:`.
**Does any new comparison look wrong? No computation fault found; one judgement point for Ramon.** I spot-checked six of them (HB 1089, 1837 and 1515, adopted and chaptered) with an independent line-by-line difflib of the two stored texts: every changed line in each new comparison is a real change between the two documents (the comparison's line count is larger than the real changed lines because it carries the diff header and 3 lines of context each side), and the two empty ones (HB 1030, HB 1097) are byte-identical papers. The judgement point: some of the short comparisons are mostly banner lines ("AS AMENDED BY THE HOUSE" -> "VERSION ADOPTED BY BOTH BODIES", docket and date lines) rather than bill text, and 216 comparisons are empty by construction. That is real and harmless, and is how the archive stores an identical paper elsewhere, but LegBot will be given a banner-only or empty comparison for those. I did not read all 104.

## Part 2: the save (HOLDS for a go note with Ramon's own words naming New Hampshire and the numbers)
1. Gates (Part 0) again; restore point "now" (UTC); a **mode-600 backup** (file on the host, not in a note), as in your Hawaii, Arizona, Michigan and Colorado saves (`04de9635`, `6eaff803`), of `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`, `updated_at` with the row id for ALL New Hampshire documents (expected 2,344 rows); report its row count and md5.
2. A fresh trial immediately before, identical to Part 1 and inside the band.
3. ONE run: `PYTHONPATH=<export> os-text-extract recompute-diff-order nh --commit --list <lasting path>/nh-recompute-commit-20261211.csv` (the file must not exist). **No second run, no retry on an error.** Paste the printed lines, start and end times, the list's rows and md5.
4. **A second dry run right after (the repeat-run rule) must read ALL ZEROS:** `1155 bills checked | unchanged=2344 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.

## Part 3: the read-back (counts only, then named examples)
* New Hampshire documents **2,344** (unchanged); not-a-version flags **0**; `baseline_set` **1,189** (869 + 320); `comparisons_stored` **1,189**; `comparisons_with_text` **972** (868 + 104); stored empty comparisons **217** (1 today + 216); the documents changed are exactly the list's rows (620 documents, 320 bills), all New Hampshire; **every other state's fingerprint and the whole-table document total unchanged**; errors 0.
* Named examples read back from the stored rows: HB 1030 (adopted paper: baseline "As Amended by the Senate", comparison empty; chaptered: baseline "Version adopted by both bodies", 15 lines), HB 1097 (adopted paper: baseline "As Amended by the House", empty), HB 1089 (17 and 19 lines), HB 1837 (13 and 84), HB 1515 (31 and 107).

## Stop rules (report, do not improvise, no automatic rollback)
A Part 0 gate not met (above all: the core release not done); any trial line outside the band; the two trials differ; a list row outside New Hampshire; an error in the commit; the trial after not all zero; any Part 3 count outside the lines above. Putting old values back is its own decision for Ramon.

## What it can touch
New Hampshire's `ddp_bill_version_document` rows, the columns `diff_from_previous_version`, `diff_baseline_id` (and `updated_at`, as your earlier saves) and nothing else; no bill row, no version row, no other state, no archive object. Other states are unchanged (Part 3 fingerprint).

## Not authorized
Any commit without a go note that names New Hampshire and quotes the trial numbers; any other state or `all`; **the Kansas relabel or any Kansas step** (it waits for the next scrapers image and is its own request); a relabel, refresh-extraction, re-extract, scrape, archive, load-only, people load or clean-up; LegBot; Voatz; switch-on; `replica_routing`; any manifest edit; a restart, rollout or rebuild; any core change or pin move; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; any document text or secret in a reply (counts and fixed lines only).

## Way back
The restore point is the last resort and only if Ramon asks. The list records each changed document's old baseline; the mode-600 backup holds the old values of all New Hampshire documents' diff columns and `updated_at`. What cannot be recalled: comparisons already served by api-v3 or used by LegBot between the save and any undo.

## What I check on the Mac afterwards (read-only)
Once the replica has the save: the Part 3 counts; the named examples; a repeat trial on `33730c11` reading all zero; `quality_check.py --structural nh` (still passing); other states unchanged. Then `reply-verified` (not a go).

## Not verified
Production's own numbers (mine are the Mac replica's, which equals production's 2,344 documents); the host's document ids (my lists hold Mac ids); whether a New Hampshire scrape has landed since 14:00 UTC; how LegBot treats the 216 empty and the banner-only comparisons (not run); I read the comparison text of six papers, not all 420.

Tickets: OPEN-1573, OPEN-1030; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
