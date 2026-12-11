# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Colorado `recompute-diff-order co` on core `1a1f080d`, 1,698 NEW comparisons, trial then save. OPEN-1560, OPEN-1018, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States (asked for by the PM)

**NOT A GO.** No go is stated or quoted. Stages need nothing (computed on read; Colorado 0 of 3,712 unstaged on `1a1f080d`). This note is only about stored comparisons.

## ORDERING (read this first, honest): run it AFTER the planned Colorado re-scrape and its archive, unless Ramon wants the change summaries sooner
The planned Colorado re-scrape (image v185, manifest pull, then the archive) may add or change documents. A recompute reads the documents stored at that moment.
* **Recompute BEFORE the re-scrape:** safe (it only adds comparisons to documents that exist now; it writes no text), but any document the archive later adds or replaces needs its own second recompute, and a replaced document's pointer may need a correction. Two runs, two goes.
* **Recompute AFTER the archive ends:** one run covers everything. **My recommendation: AFTER, unless Ramon wants the Colorado change summaries sooner** (then running now is fine, with the second recompute accepted).
* **Either way THE NUMBERS BELOW MUST BE RE-TAKEN right before the save** (and, if the re-scrape runs first, after its archive has ended): the count already moved with the last archive (941, then 1,698). If a Colorado scrape or archive has run since this note, take Part 1 fresh and report it; do not assume the expected lines. Nothing here is a go.

## What I need from you
1. **Part 0 (read-only, now):** gates and baselines.
2. **Part 1 (read-only trial):** `recompute-diff-order co --dry-run --list <new file>` TWICE; paste the exact lines, the list's row count and md5.
3. **Part 2 (the save; HOLDS for a `go-` note with Ramon's own words naming Colorado and the numbers Part 1 printed):** ONE `--commit`, only if a fresh trial just before reads inside the band.
4. After it: second dry run all zero, read-back, one report note, then stop until I post `reply-verified`.

## What it does (plain words)
Colorado's archive ended 04:53 UTC. The replica holds all 3,712 documents but only 1,033 have a stored comparison. The save adds the other **1,698 comparisons** (all NEW: nothing existing is rewritten or cleared; 519 bills; all PDF; Revised 502, Rerevised 446, Final Act 442, Signed Act 239, Resolution/Memorial 69). api-v3 and LegBot then serve comparison text for those papers. This is a visible change, not a tidy-up. It writes no document text.

## The code (Route B: throwaway export, no restart)
Core `1a1f080dd12ae3976795e8618543c6fbaa317e38`: `git archive 1a1f080dd12ae3976795e8618543c6fbaa317e38 openstates` into an empty scratch folder, `PYTHONPATH=<folder>`, the production virtualenv's Python. Prove it: `openstates.__file__` prints the export's path; `md5sum <folder>/openstates/cli/text_extract.py` prints **`5fd2929779cd43c299bac138b16a1fda`**. Every write sits under `if commit`; a dry run writes only the list you name. Never run it on an older core than the live one.

## Part 0: gates and baselines (read-only; again before Part 2)
* **Nothing in flight for Colorado:** no scrape, load, archive, people load, refresh or recompute running or ended in the last 10 to 12 minutes; no ddp-sync job in that window; **the planned re-scrape (image v185, manifest pull, archive) is NOT started** (if it has started, stop here and report; this is the "after" case above).
* Not Sunday 02:00 to 04:30 UTC; 20 minutes clear of the nightlies (WA 02:30, USA 03:00, PA 04:00); not the broker chain 05:00 to 07:10.
* **Restore point:** record "now" (UTC) before the save (the latest restorable time if readable).
* **Backup before the save, as in your HI/AZ/MI saves (`04de9635`):** mode-600 backup of the columns `diff_from_previous_version`, `diff_baseline_id`, `is_bill_version`, `updated_at` of Colorado's documents (3,712 rows), with its md5.
```sql
-- Mac: documents 3712, distinct (bill, address) 3712, not_a_version 0, baseline_set 1033, diff_set 1033
select count(*) as documents, count(distinct (d.bill_id, d.source_url)) as distinct_bill_address,
       count(*) filter (where d.is_bill_version is false) as not_a_version,
       count(*) filter (where d.diff_baseline_id is not null) as baseline_set,
       count(*) filter (where d.diff_from_previous_version is not null) as diff_set
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:co/government';
-- Mac: stale 0
select count(*) filter (where not cur) as stale
from (select exists(select 1 from opencivicdata_billversion v where v.bill_id=d.bill_id and v.note=d.version_note and v.date=d.version_date) as cur
      from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
      join opencivicdata_legislativesession s on s.id=b.legislative_session_id
      where s.jurisdiction_id='ocd-jurisdiction/country:us/state:co/government') x;
```

## Part 1: the trial (read-only)
`PYTHONPATH=<export> os-text-extract recompute-diff-order co --dry-run --list <lasting path>/co-recompute-trial1-<date>.csv`, then `...trial2...` (identical).
**Expected (MEASURED fresh on the Mac replica, run twice more just now, identical to the two earlier runs):**
```
co: [DRY RUN] 708 bills checked | unchanged=2014 corrected=1698 nulled=0
co: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
co: [DRY RUN] diff_baseline_id: set=1698 changed=0 cleared=0
  change list: <path> (1698 documents)
```
My list: 1,698 rows plus header, md5 `99a14c962d5f5b634477ad348f3d5753` on all four runs (it holds Mac document ids, so compare counts by kind, not the md5). All 1,698 kind `new`.
**Band for a save, and why:** `corrected` **1,698 exactly expected; accept 1,690 to 1,710**, `nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set` equal to `corrected`, `changed=0`, `cleared=0`. Reasoning: the number moved only while documents were still being archived (697, then 941, then 1,698 as the archive grew to 3,712); four runs on the finished archive read 1,698 each, so the data is settled. With no archive or scrape running it should read 1,698 on the host too. The 12-document margin each way allows for a replica-versus-host difference of a few documents; a bigger gap means the host holds different documents and must be understood before a save, not absorbed by a wider band. **STOP and report, do not save, if:** `nulled` above 0; `changed` or `cleared` above 0 (an existing comparison would be rewritten, not what was measured); `corrected` outside the band; any `is_bill_version` figure above 0; the two trials differ; the list is outside 1,690 to 1,710 rows; the output names another state; a traceback; `openstates.__file__` or the md5 not as stated; documents not 3,712 (then it is the re-scrape case: report the fresh numbers).

## Part 2: the save (HOLDS for a go note)
1. Gates; restore point; backup with md5; fresh trial identical to Part 1 and inside the band.
2. ONE run: `PYTHONPATH=<export> os-text-extract recompute-diff-order co --commit --list <lasting path>/co-recompute-commit-<date>.csv`. Paste the lines, the list's row count and md5, start and end times, exit code.
3. **Second dry run right after must read all zero:** `corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.
4. **Read-back:** documents 3,712 (or the fresh figure); not-a-version 0; **baselines set 2,731 (1,033 + 1,698)** and stored comparison texts 2,731; errors 0. **Name at least these examples (identifiers only), each with the paper it is now compared against and the line count of its stored comparison (a count, not text):** **HB 1188 "Revised" against "Reengrossed"; HB 1188 "Rerevised" against "Revised"; HB 1188 "Final Act" against "Rerevised"; HB 1004 "Signed Act" against "Final Act"; SJR 15 "Resolution/Memorial" against "Revised".** (The line counts are not known before the save: the dry run does not print them; I will compare yours against the Mac's after the replica has the save.) Other states' counts unchanged.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Colorado recompute-diff-order save as in the note: ONE commit, only if a fresh trial reads corrected 1,698 (inside 1,690 to 1,710), nulled 0; it adds 1,698 new comparisons"

## Not authorized
Any commit without a go naming Colorado and these numbers; any other state or `all`; the Colorado re-scrape, manifest pull, image launch or archive; a relabel, refresh-extraction, people load, re-import, LegBot, search refresh or embedding; a core pin move or restart; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; S3 deletes; Voatz; any document text or secret in a reply (counts and fixed lines only).

## Rollback and what cannot be undone
The restore point is the last resort, only if Ramon asks. The list records every changed document (all `new`); the backup holds the diff columns of all 3,712 rows. Undoing means returning those 1,698 documents to no comparison; comparisons already served by api-v3 or used by LegBot in between are not recalled.

## What I check on the Mac afterwards (read-only; mine)
Once the replica has the save: Colorado documents 3,712 (or fresh); baselines 2,731; the five named examples against the papers above and their line counts equal yours; a repeat trial all zero; stage gate still 0 unstaged; no other state changed. Then `reply-verified-co-recompute` (not a go).

## Not verified
Production's own counts (mine are the Mac replica's); whether the re-scrape changes documents; the restore point and backup (on the host).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
