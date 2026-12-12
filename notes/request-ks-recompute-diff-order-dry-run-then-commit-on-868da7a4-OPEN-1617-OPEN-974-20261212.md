# REQUEST (NOT A GO: Part 1, the dry run, is read-only and may run; Part 2, `--commit`, HOLDS until Ramon's OWN words at prod): Kansas `recompute-diff-order ks` on core `868da7a4`. OPEN-1617, OPEN-974, epic OPEN-146. 2026-12-12, Onboarding New States

**NOT A GO.** No go stated or quoted. **The commit needs Ramon's own go in the prod agent's session naming Kansas and the numbers the dry run printed.** Same shape as the Vermont and New Hampshire recomputes.

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines and the backup.
2. **Part 1 (read-only trial, no go needed once Part 0 holds):** `recompute-diff-order ks --dry-run --list <file>`. Paste the exact lines. Do not commit.
3. **Part 2 (the write; HOLDS for a go note naming Kansas and the numbers):** the commit, once. Then a repeat trial. Then stop until I post `reply-verified-ks-recompute`.

## Why (plain words)
Core #300 (OPEN-1617) teaches Kansas version order: each bill's amended texts go in the order the legislature took them (the bill's own chamber's committee text, its Committee of the Whole, final action, then the other chamber's, then Enrolled). The scrape on image v190 does not change stored order (the old code ranked every Kansas amended text the same, so the scraper's row order stayed, and that order matches the legislature's real order on none of 181 bills I could check against dated actions). Today 500 stored comparison baselines point at a version that comes after the document in the right order. The stored rows change only through this command.

Number to use: the rule changes **192 bills** (every bill with 2 or more amended texts, no other), **563 versions (HTML + PDF), 1,126 documents**. The "82 bills" in the #300 text is wrong (it compared the new rule against plain name order, which is not the stored order); the code is right. The PM / Website Upgrades will correct the PR text; do not edit it.

## The code (full sha)
**Core `868da7a4a2cfbc6747a17aa7ec97546688d5e0eb`** (core `main`, PR #300), from a throwaway worktree or an export made with exactly `git archive 868da7a4a2cfbc6747a17aa7ec97546688d5e0eb openstates` into an EMPTY folder, on `PYTHONPATH` (never an older core: an older core has no Kansas order rule and prints zeros). Prove the rule is present and paste the lines: `git rev-parse HEAD` of the worktree (or the commit used for the archive) equals the full sha; `python -c "import openstates; print(openstates.__file__)"` points at that folder; `grep -c "def version_rank" openstates/ddp_states/ks.py` prints **1**; `grep -c "_AMENDED_NAME" openstates/ddp_states/ks.py` prints **2**; `md5sum openstates/cli/text_extract.py` prints `a43c8b9d4074d6b32a10302662f5a903`. Image v190 carries this core; the recompute does not run in the image and does not wait for any pin move.

## Gates (before Part 1 and again before Part 2)
* **No Kansas scrape, load, archive, other recompute or ddp-sync job in flight, and none in the last 10 to 12 minutes.** Kansas has no `openstates_scrape.timing` entry, so it runs on the default: weekly, **Sunday 02:00 UTC**. Do NOT run in the Sunday 02:00 window or the hours after it (every weekly state starts then and each state's archive and LegBot run follow its own scrape), nor in the nightly windows (WA 02:30, USA 03:00, PA 04:00 and the hours after). Check the entry is still absent before you pick a time.
* The v190 Kansas scrape (run `ks-bd08de222404`, done 2026-12-12 10:51 UTC) is read back by me (`86fd9f9` in ddp-sync and its correction); Kansas has not been rescraped since.
* **Part 2 only:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time); a repeat dry run just before Part 2 prints the same numbers as Part 1; the backup below is taken and verified.

## Part 0: baselines (read-only SQL; paste the rows; mine are measured on my read-only copy, so production's may differ a little: say so, do not guess why)
```sql
-- Kansas 2025-2026: bills, versions, documents, with a comparison, with a baseline, errors.
-- Mine: 1,483 | 2,611 | 5,222 | 2,094 | 2,094 | 0
select count(distinct b.id),
       (select count(*) from opencivicdata_billversion v2 join opencivicdata_bill b2 on b2.id=v2.bill_id
          join opencivicdata_legislativesession s2 on s2.id=b2.legislative_session_id
          where s2.jurisdiction_id='ocd-jurisdiction/country:us/state:ks/government' and s2.identifier='2025-2026'),
       count(*), count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ks/government' and s.identifier='2025-2026';
```
Also keep, for Part 3, the count and md5 of (document id, `diff_baseline_id`, md5 of `diff_from_previous_version`) for Kansas, and for the whole table the document total (`select count(*) from ddp_bill_version_document`) and the same fingerprint of every OTHER state's rows.

**Backup first (before Part 2, not needed for Part 1):** a mode-600 file on the host (not in a note) with, for ALL Kansas documents (expected 5,222 rows): document id, `diff_baseline_id`, `diff_from_previous_version`, `is_bill_version`, `updated_at`. Report its row count and md5. (It holds the old baseline pointers and comparison text of the 1,126 documents to be changed and of every other Kansas document.)

## Part 1: the trial (read-only; one run; no `--commit`)
`PYTHONPATH=<the copy> os-text-extract recompute-diff-order ks --dry-run --list <lasting path>/ks-recompute-dry1-20261212.csv`
**Expected EXACTLY (measured by me on core `868da7a4`; the same command on the older core `beb02448` prints `corrected=0 ... changed=0`):**
```
ks: [DRY RUN] 1483 bills checked | unchanged=4103 corrected=1119 nulled=0
ks: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
ks: [DRY RUN] diff_baseline_id: set=0 changed=1126 cleared=0
  change list: <file> (1126 documents)
```
That is: corrected 1,119 documents; baseline changed on 1,126 documents = 563 versions (HTML + PDF) on 192 bills; 0 nulled; 0 not-a-version. The list has 1,126 rows plus a header (1,127 lines): 1,119 `corrected` and 7 `unchanged` (a new baseline pointer, same comparison text; seven PDF documents). Paste the exact lines, the list's row count and md5, start and end times, and the count of distinct bills in the list (**192**). **Any difference from these lines = STOP and report; do not commit; do not guess why.** Also stop if the output names another state, a traceback appears, or Part 0 shows versions not 2,611 or documents not 5,222 (a new load makes the numbers void).

## Part 2: the commit (HOLDS for a go note naming Kansas and these numbers)
1. Gates and the backup done; restore point recorded; a repeat dry run just before prints the same lines.
2. **One run, all-or-nothing, never retried with a different number:** `PYTHONPATH=<the copy> os-text-extract recompute-diff-order ks --commit --list <lasting path>/ks-recompute-commit-20261212.csv` (the file must not exist). Paste the printed lines, the start and end times, the list's rows and md5.
3. **Trial after (read-only):** expect `corrected=0 nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set=0 changed=0 cleared=0` (0 documents).
4. **Read-back:** the Part 0 query again: bills 1,483, versions **2,611**, documents **5,222** (nothing added or removed), errors 0, comparisons and baselines 2,094 each.
5. Report the lines as printed, the times, the restore point. No restart, no scrape, no LegBot.
6. **Rollback, only if Ramon asks:** the backup holds the old baseline pointers and comparison text; putting them back is by hand under a go. The restore point is the last resort. What cannot be recalled: comparisons served by api-v3 or used by LegBot between the save and any undo.

## Stop rules (report, do not improvise, no automatic rollback)
Any count differing from the dry run; any document nulled or any baseline cleared; any error or traceback; the commit touching a bill outside the 192 (the list's bill count is not 192); the two trials differing.

## Not authorized
Any commit without a go naming Part 2 and its numbers; any other state or `all`; `--flags-only`, `--baseline-only`, `--wordwise`, `--undo`; a scrape, load, re-import, re-extract, relabel, archive run, restore or people load; any manifest change or rollout; any core pin change, image build, or restart of ddp-sync or api-v3; `replica_routing`, `legbot_replica`, session rows, scorecard steps, LegBot, Voatz, timing entries, `archive.enabled`, `status` or any switch-on; any value or secret in a reply.

## What I check on my read-only copy afterwards (once it has the save; mine)
* **192 bills reordered:** for every bill with 2 or more amended texts the stored version order equals the new rule's order (a trial on my copy reads `corrected=0 nulled=0`); Introduced first and Enrolled after every amended text on every one; substitute papers unchanged; the other **1,291 bills untouched** (their comparison hashes and baseline pointers equal the fingerprint kept before).
* **1,126 baselines changed; stored baselines that point at a LATER version: 500 documents to 0;** 0 pointers to another bill, another media type or itself.
* Versions **2,611** and documents **5,222** unchanged; stage counts unchanged (Failed 1,021, In committee 36, Introduced 82, Passed one chamber 29, Passed both 21, Signed 276, Vetoed 18).
* Text noise over every stored comparison (now 7.2% over 2,083 comparisons): comparisons are recomputed, so the figure may change; I report the new figure (no expected direction).
* A hand read of the 10 bills read before (HB 2522, SB 439, SB 14, SB 380, HB 2054, HB 2357, SB 74, SB 254, SCR 1603, HB 2107). Then `reply-verified-ks-recompute` (not a go) and the result on OPEN-1617 and OPEN-974. The Kansas LegBot sample rerun and the switch-on steps are not part of this request.

## Not verified
Production's numbers (all of mine are from my read-only copy); the real command itself (I ran core's own function that it calls per bill, on all 1,483 bills with their stored text, since the command needs a library my machine lacks; the counts equal an earlier dry run of the command to the document); which Committee of the Whole text HB 2054 stored.

Tickets: OPEN-1617 (core #300), OPEN-974; epic OPEN-146.

Written by the Onboarding New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
