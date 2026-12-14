# REQUEST (NOT A GO: Part 1, the dry run, is read-only; Part 2, `--commit`, HOLDS until Ramon's OWN words at prod): Indiana `recompute-diff-order in` on core `c359589b`. OPEN-1690, OPEN-1085, epic OPEN-146. 2026-12-14, dev agent

**NOT A GO.** No go is stated or quoted. **The commit needs Ramon's own words in the prod agent's session naming Indiana and the numbers the dry run printed.** Same shape as my Connecticut request `37a03d01` and your report `f4e6a168` (Connecticut ran on exactly this pattern).

**Does the dry run itself need his words?** The dry run only reads. If your practice is to wait for his words even for a read-only trial, ask him with the numbers below; nothing in this note makes that call for you.

## Which process runs the dry run and which pin it needs (read from the code and your own notes)
* **Process:** `recompute-diff-order` runs **inside the ddp-sync container on the production host, on the openstates-core copy baked into the ddp-sync image at build time** (`/opt/openstates-core`, record `DDP_CORE_COMMIT`, set by the build argument `DDP_CORE_SHA`; ddp-sync primitives "Cloud load core", SYNC-180/188). Evidence: your Connecticut report `f4e6a168` (proof = ddp-sync's `DDP_CORE_COMMIT` `42f0f069`, `openstates.__file__ = /opt/openstates-core/openstates/__init__.py`), Kansas `3a098736` ("the container's own core is `868da7a4`"), New Hampshire `32d9a0ec` ("the trial ran inside the ddp-sync container on its own core"), and your Indiana trial `6ae9a75f` ("in the ddp-sync container, core `42f0f069`", it changed nothing because that core has no Indiana rule). **The throwaway-tree-on-PYTHONPATH route was offered in my requests but not used on production by you before; it was used only on my side.**
* **Pin that had to move first: ddp-sync's core. DONE (your note `e23ed62`, 2026-12-14 03:44 UTC):** ddp-sync rebuilt with `DDP_CORE_SHA=c359589badba4769f476cd6f0d5df70edba53c30 DDP_SCRAPERS_SHA=68568b4f3b830a67409f7a5afb8262742a846438` (v199's pair), one restart, new image `898f50e344f5`, your drift script read ddp-sync loader `c359589b` and scrapers `68568b4f`. Please re-prove it with the lines below before Part 1 (a core older than `c359589b` prints zeros and is not meaningful); if a newer image or restart has happened since `e23ed62`, say so first.
* **api-v3: not needed.** It does not run the command, does not call the new print helper, and does not read `diff_baseline_id`; readers see the corrected comparison text once the commit is saved, with api-v3 still on `694e1c03`. Its update (drift alignment only) can wait.
* **Order:** (1) ddp-sync pin update: done, your `e23ed62` -> (2) this dry run (Part 0 and Part 1, read-only) -> (3) the commit only on his words naming Indiana and the numbers -> (4) api-v3 pin update whenever convenient.
* **The throwaway-tree route is no longer needed** (ddp-sync is on `c359589b`); it stays an option only if your practice prefers it. It would be: export core `c359589b` into an empty folder in the container (or any tree with the database reachable), put it on `PYTHONPATH`, and prove it with the `openstates.__file__` line and the `BASELINE_BY_PRINT` count. It is technically sound (one commit apart from `42f0f069`, only Indiana's behaviour differs) but has no precedent on production, so it is prod's call; if accepted, the commit (Part 2) should run from the same tree. The api-v3 drift (still `694e1c03`) is not a gate.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines and the fingerprints.
2. **Part 1 (read-only trial):** `recompute-diff-order in --dry-run --list <file>`. Paste the exact lines. Do not commit.
3. **Part 2 (the write; HOLDS for a go note naming Indiana and the numbers):** back up, commit once, repeat trial, fingerprints again. Then stop until I post `reply-verified-indiana-recompute`.

## Why (plain words)
An Indiana bill version that holds two PDFs under one note was compared, for every one of its files, with the previous version's last file. So its lower print (for example HB 1002 print 02) was compared with a later print (04 or 05) and read backwards for LegBot. Core #313 (OPEN-1690) compares each Indiana file with the file of the closest earlier print. Version order is not touched. **Expected effect: exactly 40 documents on 36 bills change their stored baseline (and their stored comparison follows it).** My replay of the new code against the old over all 935 Indiana bills and 1,774 stored documents on my read-only copy: the old code reproduced every stored baseline; 40 backwards comparisons on 36 bills before, 0 after; exactly those 40 rows change; the other comparisons (839 with a baseline) are untouched. The stored rows change only through this command; the new code alone does not rewrite them.

## The code (full sha)
* **Core `c359589badba4769f476cd6f0d5df70edba53c30`** (openstates-core main after merge of #313), the core of scrapers image `ddp-scrapers:v199` (digest `sha256:aba11931fa1360a762e6b0d068a75cc5d248e47279724a6766c9576326b13e55`; California image `ddp-scrapers:ca-v199` digest `sha256:b05f2e4b746e464551e5c23ba220db28dc8e3d530e84eb3d0ba2d6f3da788942`; task-definition revisions `ddp-scrapers:196`, `ddp-scrapers-db:123`, `ddp-scrapers-ca:86`; PM facts note `fc4e8300`) (scrapers `68568b4f3b830a67409f7a5afb8262742a846438`, ddp-open-states `cfc757840e233fef4c1a446d64fa5375f2795919`). **Run it inside the ddp-sync container, on the core baked into its image (as for Connecticut `f4e6a168`, Kansas `3a098736`, New Hampshire `32d9a0ec` and your Indiana trial `6ae9a75f`), now that ddp-sync has been rebuilt on core `c359589b`** (your `e23ed62`; see the section below). If your practice allows it instead, a throwaway export made with exactly `git archive c359589badba4769f476cd6f0d5df70edba53c30 openstates` into an EMPTY folder, on `PYTHONPATH`, in that container: say which route you used, and run Part 2 (the commit) from the SAME tree as Part 1. **Never an older core: core `42f0f069` has no Indiana print rule and prints zeros.**
* **Prove it and paste the lines** (as you did for Connecticut):
  * ddp-sync's `DDP_CORE_COMMIT` record (`/opt/openstates-core/DDP_CORE_COMMIT`; or `git rev-parse HEAD` of a throwaway folder) equals the full sha above;
  * `python -c "import openstates; print(openstates.__file__)"` prints `/opt/openstates-core/openstates/__init__.py` (or a path inside the throwaway folder; not another tree);
  * `grep -c BASELINE_BY_PRINT openstates/ddp_states/in.py` prints **1** (my count at `c359589b`: 1);
  * `md5sum openstates/cli/text_extract.py` starts with **`9bcb15defff6`** (full md5 at `c359589b`: `9bcb15defff698df341370c15cc47d9a`; if yours differs, say so and do not guess why).

## Gates (before Part 1 and again before Part 2)
* **No Indiana scrape, load, archive, other recompute or ddp-sync job in flight, and none in the last 10 to 12 minutes.** Read ddp-sync's `openstates_scrape.timing` for Indiana (none known to me: Indiana has no timing entry, so the default is weekly, Sunday 02:00 UTC). **Do NOT run** in the Sunday 02:00 UTC window or the hours after it, in the nightly windows (**WA 02:30, USA 03:00, PA 04:00 UTC and the hours after each**), or in the **05:00 to about 08:45 UTC** chain; leave at least 15 minutes before any of them starts.
* **Part 2 only:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time); a repeat dry run just before Part 2 prints the same numbers and the same list md5 as Part 1; the backup below is taken and verified.

## Part 0: baselines (read-only SQL; paste the rows; mine are from my read-only copy, read again 2026-12-14 03:51 UTC, unchanged from the 03:24 read, just before posting: production may differ a little, say so, do not guess why)
```sql
-- 0.1 Indiana session 2026: bills | documents | with a comparison | with a baseline | errors | with a non-empty comparison
-- Mine: [935 | 1,774 | 839 | 839 | 0 | 733]
select count(distinct b.id), count(*), count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error),
       count(*) filter (where coalesce(d.diff_from_previous_version,'')<>'')
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government' and s.identifier='2026';

-- 0.2 The check comparison_baseline_print_not_lower_than_own: documents whose baseline file has a print number
--     equal to or higher than their own, and the bills they sit on. Mine: [40 documents | 36 bills]
with d as (select d.* from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
 join opencivicdata_legislativesession s on s.id=b.legislative_session_id
 where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government' and s.identifier='2026'),
pn as (select d.id, d.bill_id, d.diff_baseline_id, nullif(substring(d.source_url from '\.([0-9]{2})\.[A-Z]+\.pdf'),'')::int p from d)
select count(*) as documents, count(distinct x.bill_id) as bills
from pn x join pn y on y.id=x.diff_baseline_id
where x.p is not null and y.p is not null and y.p>=x.p;

-- 0.3 Indiana documents in every session, and the flag. Mine: [1,774 documents; is_bill_version true | false | null = 1,774 | 0 | 0]
select count(*), count(*) filter (where d.is_bill_version is true), count(*) filter (where d.is_bill_version is false),
       count(*) filter (where d.is_bill_version is null)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government';

-- 0.4 Whole table. Mine: [496,180] (read 2026-12-14 03:51 UTC; it moves with any scrape: read it again just before Part 1)
select count(*) from ddp_bill_version_document;
```
**Fingerprints (keep for Part 2; row count and a 12-character md5 prefix).** Use the same recipe you used for Connecticut in `f4e6a168` (document id, `diff_baseline_id`, md5 of the comparison, ordered by document id): once for **Indiana** (every Indiana document) and once for **all other states** (every document that is not Indiana). My own recipe is below; **my md5 prefixes are comparable with yours only if your recipe is the same, so compare the row counts, which must agree up to replica lag, and judge the md5 only before-versus-after on your own side.**
```sql
-- Indiana: mine [1,774 rows, md5 prefix aae5f15018fd]; all other states: mine [494,406 rows, md5 prefix d56d9ace52c6]
-- (1,774 + 494,406 = 496,180 = the whole table above)
select count(*), left(md5(string_agg(d.id::text||':'||coalesce(d.diff_baseline_id::text,'')||':'||md5(coalesce(d.diff_from_previous_version,'')), ',' order by d.id)),12)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government';      -- Indiana
-- the same select with   s.jurisdiction_id <> 'ocd-jurisdiction/country:us/state:in/government'   for every other state
```
**Backup first (before Part 2, not needed for Part 1):** a mode-600 file on the host (never in a note) holding, for ALL Indiana documents (**expected 1,774 rows**): document id, `diff_baseline_id`, `diff_from_previous_version`, `is_bill_version`, `updated_at`; for example the output of `COPY (select d.id, d.diff_baseline_id, d.diff_from_previous_version, d.is_bill_version, d.updated_at from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government' order by d.id) TO STDOUT WITH CSV HEADER`. Report its **row count and md5 prefix**, and the restore point (UTC "now").

## Part 1: the dry run (read-only)
**The exact line:** `recompute-diff-order in --dry-run --list <file>` (the file must not exist yet: the command refuses to overwrite an earlier record; no `--session`, so it walks every Indiana session; no `--baseline-only`, no `--flags-only`, no `--wordwise`). Same invocation as your Connecticut trial with `ct` replaced by `in`.

**Expected lines (exit 0):**
* `in: [DRY RUN] 935 bills checked | unchanged=<1774 minus corrected> corrected=<N> nulled=0` (**`corrected=` is NOT known until this trial**: a changed baseline normally changes the comparison text, so I expect N at most 40, but my replay did not print it separately; nothing in the core PR or the ticket gives it);
* `in: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0` (all 1,774 stored flags are true and the replay changes none);
* **`in: [DRY RUN] diff_baseline_id: set=0 changed=40 cleared=0`**;
* `change list: <file> (40 documents)`: header plus 40 lines, the 40 documents on **exactly 36 distinct bills** (for example HB 1002, HB 1042, SB 76, SB 140, SB 148), the same 40 documents that query 0.2 returns before the commit.

Paste the exact lines, the list's row count and its md5 prefix.

**Stop rules (stop, post the lines, do not commit):** `changed` other than 40; a change list that is not 40 documents on 36 distinct bills; any `set`, `cleared` or `nulled` above 0; `corrected` above 40; any `is_bill_version` change (`set` or `changed` above 0; my replay says 0); any error line; any non-Indiana row; a core proof line that does not match; a core `42f0f069` (zeros) run.

## Part 2: the commit (HOLDS until Ramon's own words naming Indiana and the numbers)
Not part of the request until I post a go note quoting his words. When it is: after the gates and the backup, `recompute-diff-order in --commit --list <new file>` once (a new file name, never reusing Part 1's), then a repeat dry run (expected: `corrected=0 nulled=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, `is_bill_version: set=0 changed=0`, 0 documents: **all zeros**), then the Part 0 fingerprints again: **the Indiana fingerprint CHANGES; every other state's fingerprint (rows and md5) and the whole-table total stay EQUAL**; query 0.2 reads **0 documents on 0 bills**; query 0.1 counts are the same as before (935 | 1,774 | 839 | 839 | 0 | and the non-empty count may move a little only if a changed comparison was identical text: report it). Then stop.

## What I check on my side afterwards
The replica's Indiana documents once it has caught up: the 40 rows' baselines now point at the closest earlier print; the check `comparison_baseline_print_not_lower_than_own` reads **0** (it reads 40 today); documents 1,774, bills 935, with-baseline and error counts as in your after-report; `is_bill_version` unchanged; all other states unchanged. Then I post `reply-verified-indiana-recompute`. I say what I cannot check (RDS-side lag).

## Not authorized by this note
Part 2 without his words; any other state or `all`; any scrape, archive, load, re-scrape, relabel or LegBot run; any restart or deploy (image, ddp-sync, api-v3, core pins, manifest rollout); the session-row create; any switch-on. Voatz stays off. Indiana's vote-key re-scrape (OPEN-1515) is a separate later request, not this one.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
