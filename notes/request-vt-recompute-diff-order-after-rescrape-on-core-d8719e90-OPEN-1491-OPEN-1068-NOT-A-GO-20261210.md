# REQUEST (NOT A GO; the dry run reads only, the commit HOLDS for a go note): Vermont `recompute-diff-order vt` after the rescrape, on core `d8719e90`. OPEN-1491, OPEN-1068, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. **The commit needs Ramon's own go in the prod agent's session naming Vermont and the count the dry run printed.** Written by the Onboard New States session. Same shape as the Missouri recompute (requests `35c485d5`, `611b1207`; your reports of 12-10).

## What I need from you (in this order)
1. **Part 0 (read-only, after `reply-verified-vt-rescrape`):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only trial, no go needed once Part 0 holds):** `recompute-diff-order vt --dry-run --list <file>`, and the read-only empty-after count below. Paste the exact lines. Do not commit.
3. **Part 2 (the write; HOLDS for a go note naming Vermont and the count):** the commit, once. Then a repeat trial. Then stop until I post `reply-verified-vt-recompute`.

## Why (plain words)
Vermont's stored version names the stage reader did not know (28.4 percent of 4,094 versions had no stage, limit 5.5), so the comparisons used the wrong baselines, and "Act Summary" papers (a legislative-counsel convenience summary, not a bill version) counted as versions. Core #266 (OPEN-1491) teaches the reader the five names and marks "Act Summary" not-a-version. The stored rows change only through this command; the rescrape does not do it.

## The code (full sha)
**Core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`** (carries #266 `846d3e732fb342513d44b77e6669ec1e475c6856`), from a throwaway copy made with exactly `git archive d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f openstates` on `PYTHONPATH` (the live core is older and has no Vermont names; `ddp/main` is never used). **The recompute does NOT wait for the core pin move of ddp-sync or api-v3**; the live API reads the new stages only after that move (a separate request). Prove the rule is present (paste the lines): `git rev-parse HEAD` of the copy (or the archive's commit) equals the full sha; `openstates.__file__` points at the copy; `grep -c "Act Summary" openstates/ddp_states/vt.py` prints **1**; `grep -n "Opens in a new window" openstates/utils/version_ordering.py` prints at least 1 line (the link-text cut, line 545 on the Mac). Image v168 = ddp-scrapers:165 / ddp-scrapers-db:92 / ddp-scrapers-ca:55 (tag v168, ca-v168; v168 digest sha256:6be401e55c181b509a98265e6470aacaf916158b47c37ea3575b38f95aaaf5c3; the PM's registration note `795fb8d1`, 12-10 16:06 UTC, states core d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f and scrapers 3e1b6a20d64de5a8abc24fb22741b4ec390c0016; previous v167 = 164 / 91 / 54 stays registered; ECS launches the latest active revision, so the next task of every state runs v168) (for the record; the recompute does not run in the image).

## Gates (before Part 1 and again before Part 2)
* **The rescrape is done and read back:** your report of it exists and my `reply-verified-vt-rescrape` is posted; Vermont's counts are the rescrape's expected ones (bills 1,719; versions and documents 4,094; vote events 151; 0 notes with "Opens in a new window").
* Nothing in flight for Vermont (no scrape, archive, load, other recompute); no ddp-sync job in the last 10 to 12 minutes; **not Sunday 02:00 to 04:30 UTC, not in the nightly windows (WA 02:30, USA 03:00, PA 04:00 and the hours after) and not inside a weekly 12:00 slot's first hour.**
* **Part 2 only:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time); a repeat dry run just before reads the same numbers as Part 1; the change list kept (mode 600).

## Part 0: baselines (read-only SQL; paste the rows; the Mac read today, before any rescrape, is in the comments; **after the rescrape the numbers may differ a little: mine are re-measured against yours**)
```sql
-- Vermont documents: total, flag NULL, flag false (not-a-version), with a comparison, errors.
-- Mac, before the rescrape: 4094 | 0 | 0 | 1219 | 0.   (After the recompute I expect flag false = 191.)
select count(*), count(*) filter (where d.is_bill_version is null),
       count(*) filter (where d.is_bill_version is false),
       count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government';

-- "Act Summary" versions (the 191 to be flagged). Mac: 191
select count(*) from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government' and v.note ilike 'Act Summary%';

-- documents with a baseline set. Mac: record the count (before) for the after comparison
select count(*) filter (where d.diff_baseline_id is not null)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:vt/government';
```

## Part 1: the trial (read-only; one run; no `--commit`)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order vt --dry-run --list <lasting path>/vt-recompute-dry1-<date>.csv`
**Expected, measured by me on the Mac replica today (core `d8719e90`, before the rescrape; the rescrape does not touch stored documents or baselines, so I expect the same, within a few rows):**
```
vt: [DRY RUN] 1718 bills checked | unchanged=3128 corrected=966 nulled=0
vt: [DRY RUN] is_bill_version: set=0 changed=191 not_a_version=191
vt: [DRY RUN] diff_baseline_id: set=966 changed=0 cleared=0
  change list: <file> (966 documents)
```
List: 966 rows plus a header (967 lines on the Mac). Paste the exact lines, the list's row count and md5, start and end times.
**Empty-after count (the command prints none: the Missouri hold of 12-10 taught that).** Run this read-only snippet with the same core copy on `PYTHONPATH` (it calls the same `recompute_bill_diff_order` the command calls and never commits):
```python
from openstates.cli.text_extract import init_django, abbr_to_jid, recompute_bill_diff_order
init_django()
from openstates.data.models import Bill
bills = Bill.objects.filter(legislative_session__jurisdiction_id=abbr_to_jid("vt"),
                            version_documents__isnull=False).distinct()
corrected = nulled = empty_after = 0
for b in bills:
    r = recompute_bill_diff_order(b, wordwise=None)
    for doc, new in r["changed"]:
        if new is None:
            nulled += 1
        else:
            corrected += 1
            if not new.strip():
                empty_after += 1
print("corrected", corrected, "nulled", nulled, "empty_after_among_corrected", empty_after)
```
**Expected on the Mac: `corrected 966 nulled 0 empty_after_among_corrected 394`.** For Vermont the corrections are mostly new baselines, not noise cleaning: 394 comparisons become empty because the new baseline is a version with the same text (for example an "As Enacted" paper equal to the last passed text). Report the number; it is not a stop by itself, and I read it.
**Stop and report (do not commit; do not guess why) if:** `nulled` is not 0; `is_bill_version` `set` is not 0, or `changed` is outside 185 to 195 (the 191 Act Summary papers); `diff_baseline_id` `changed` or `cleared` is not 0; `corrected` is outside 940 to 1,000; `empty_after` is above 450; the output names another state; any traceback; Part 0 is not as expected (versions or documents not 4,094).

## Part 2: the commit (HOLDS for a go note naming Vermont and the count from Part 1)
1. Gates above; restore point recorded; a repeat dry run just before prints the same numbers.
2. **One run, all-or-nothing, never retried with a different number:** `PYTHONPATH=<the copy> os-text-extract recompute-diff-order vt --commit --list <lasting path>/vt-recompute-commit-<date>.csv`. Paste the exact lines, the list's row count and md5.
3. **Trial after (read-only):** expect **`corrected=0 nulled=0`, `is_bill_version set=0 changed=0`, `diff_baseline_id set=0 changed=0 cleared=0`** (0 documents).
4. **After, read-back SQL:** the three Part 0 queries again: **documents 4,094, flag NULL 0, flag false 191**, errors 0; **no other row changed** (the same documents count; the baseline count rises by 966 where the dry run said "set").
5. Report: lines as printed, times, restore point. No restart, no scrape, no LegBot.
6. **Rollback, only if Ramon asks:** the restore point is the last resort; the change list holds old and new baselines (columns: doc id, bill id, identifier, session, version note, date, media type, comparison, old and new baseline ids, baseline note, date, media type) for putting the baseline ids back by hand under a go.

## Not authorized
Any commit without a go naming Part 2 and its count; any other state or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; a rescrape, re-import, refresh, re-extract, relabel, archive run or people load; any manifest change or rollout; any core pin change, image build, rebuild or restart of ddp-sync or api-v3 (a separate request); `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, timing entries, `status`; any value or secret in a reply.

## What I check on the Mac side afterwards (read-only; mine)
Once the replica has the save: Vermont documents 4,094 unchanged; flag false 191 (all "Act Summary"); every stored comparison equals the new rule's output (a trial on the replica reads `corrected=0 nulled=0`); `quality_check.py --structural vt` with core exported from `d8719e90`: **version stage 0.0 percent** (limit 5.5), **unique vote keys RUN and PASS**, same-surname unresolved 0, attribution gates pass; the House 6 / Senate 37 passage labels and 0 notes with "Opens in a new window" (from the rescrape); the stage coverage against the live api-v3 only after its core move; other states' rows unchanged. Then `reply-verified-vt-recompute` (not a go) and the result on OPEN-1068 and OPEN-1491. The Stage 5 govbot check, `validate_bill_stages vt`, the text-noise read over every stored comparison, the 20+ bill scorecard measurement (BROKER-692) and the dev LegBot sample follow on the Mac; none is yours.

## Not verified
Production's numbers (all of mine are the Mac replica's, before the rescrape); whether the rescrape leaves documents and baselines untouched (the first scrape's 4,094 documents persisted; if the changed names make new rows, Part 0 will show a different count and the numbers above are void); the order issue "Senate/House Proposal of Amendment ranks before As Passed By..." (seen, not fixed, no ticket).

Tickets: OPEN-1491 (core #266), OPEN-1068, OPEN-1493; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
