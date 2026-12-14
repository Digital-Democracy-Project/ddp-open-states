# REQUEST (NOT A GO: Part 1, the dry run, is read-only; Part 2, `--commit`, HOLDS until Ramon's OWN words at prod): Connecticut `recompute-diff-order ct` on core `42f0f069`. OPEN-1658, OPEN-1031, epic OPEN-146. 2026-12-14, dev agent

**NOT A GO.** No go is stated or quoted. **The commit needs Ramon's own go in the prod agent's session naming Connecticut and the numbers the dry run printed.** Same shape as the Kansas request (`c44108c`) and the Vermont and New Hampshire recomputes.

**Does the dry run itself need his words?** I read no written rule that requires them: the Kansas request put it as "Part 1 (read-only trial, no go needed once Part 0 holds)" and the Kansas, Vermont and Indiana trials ran read-only. But for Indiana his own words named "trials only" (`68dcea6`, `155fcee`), so if your practice is to wait for his words even for a read-only trial, **ask him with the numbers below; nothing in this note makes that call for you.**

## What I need from you (in this order)
1. **Part 0 (read-only):** prove the code and the gates; take the baselines.
2. **Part 1 (read-only trial):** `recompute-diff-order ct --dry-run --list <file>`. Paste the exact lines. Do not commit.
3. **Part 2 (the write; HOLDS for a go note naming Connecticut and the numbers):** back up, then the commit once, then a repeat trial. Then stop until I post `reply-verified-ct-recompute`.

## Why (plain words)
Core #308 (OPEN-1658) teaches Connecticut version order: every "File No. <n>" copy of a bill used to rank the same, so the stored order was the database's, and it is the exact reverse of the legislature's order on every bill with two or more file numbers (the dated FILE NO. actions agree with ascending file number on all of them). Changelogs then compare the later text against the earlier one backwards. The new rule orders copies by file number. **Expected effect: exactly 62 bills change order** (my read-only count of bills with two or more File No. versions on the Mac copy is 62; core's own replay over all 1,283 Connecticut bills changed those 62 and no other). The stored rows change only through this command.

## The code (full sha)
**Core `42f0f069fcaa9387c77f9f9b1d04b85fac1ec510`** (core `main`, includes #308; the core of scrapers image v197), from a throwaway worktree or an export made with exactly `git archive 42f0f069fcaa9387c77f9f9b1d04b85fac1ec510 openstates` into an EMPTY folder, on `PYTHONPATH` (never an older core than `694e1c03`: an older one has no Connecticut file-number rule and prints zeros). Prove it and paste the lines: `git rev-parse HEAD` equals the full sha; `python -c "import openstates; print(openstates.__file__)"` points at that folder; `grep -c "_FILE_NUMBER_SCALE" openstates/ddp_states/ct.py` prints **3**; `md5sum openstates/cli/text_extract.py` prints `00b8bb6176f46344c6102f0b793fdd6f` (my copy; if yours differs, say so and do not guess why).

## Gates (before Part 1 and again before Part 2)
* **No Connecticut scrape, load, archive, other recompute or ddp-sync job in flight, and none in the last 10 to 12 minutes.** Read `openstates_scrape.timing` for ct (none known to me: the default is weekly, **Sunday 02:00 UTC**); do NOT run in the Sunday 02:00 window or the hours after it, nor in the nightly windows (WA 02:30, USA 03:00, PA 04:00 and the hours after).
* **Part 2 only:** record "now" (UTC) as the restore point (you cannot read the RDS latest restorable time); a repeat dry run just before Part 2 prints the same numbers as Part 1; the backup below is taken and verified.

## Part 0: baselines (read-only SQL; paste the rows; mine are measured on my read-only copy, so production's may differ a little: say so, do not guess why)
```sql
-- Connecticut session 2026: bills, documents, with a comparison, with a baseline, errors.
-- Mine: 1,283 | 3,099 | 1,816 | 1,816 | 0
select count(distinct b.id), count(*), count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ct/government' and s.identifier='2026';
-- Bills with two or more "File No." versions. Mine: 62
select count(*) from (select b.id from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
 join opencivicdata_legislativesession s on s.id=b.legislative_session_id
 where s.jurisdiction_id='ocd-jurisdiction/country:us/state:ct/government' and v.note ~* '^file no\.? *[0-9]+'
 group by b.id having count(*)>=2) x;
-- Whole table. Mine: 496,180 (on 12-14)
select count(*) from ddp_bill_version_document;
```
Also keep, for Part 3, the count and md5 of (document id, `diff_baseline_id`, md5 of `diff_from_previous_version`) for Connecticut, and the same fingerprint of every OTHER state's rows.

**Backup first (before Part 2, not needed for Part 1):** a mode-600 file on the host (not in a note) with, for ALL Connecticut documents (expected 3,099 rows): document id, `diff_baseline_id`, `diff_from_previous_version`, `is_bill_version`, `updated_at`. Report its row count and md5.

## Part 1: the dry run (read-only)
`recompute-diff-order ct --dry-run --list <file>`. **Expected: exactly 62 bills change order** (HB 5572 `758,673 -> 673,758`; HB 5142 `727,84 -> 84,727`; HB 5003 three copies `745,709,400 -> 400,709,745` are the ones I saw), other Connecticut bills 0, no errors. Paste the exact lines and the list's row count. **Stop rule:** any count other than 62, any error line, or a changed row for a bill without two or more File No. versions: stop, post the lines, do not commit.

## Part 2: the commit (HOLDS until Ramon's own words naming Connecticut and the numbers)
The commit, once; then a repeat dry run (expected: all zeros); then the Part 0 fingerprints again: the Connecticut fingerprint changes, **every other state's fingerprint and the whole-table total stay equal**. Then stop.

## What I check on the Mac side afterwards
The replica's Connecticut documents and the 62 bills' order (ascending file number), totals equal, other states unchanged; then I post `reply-verified-ct-recompute`. **After that (not asked of you):** the project manager re-runs the Connecticut changelog sample on the dev stack on Ramon's word, and a LegBot-only Connecticut draft PR becomes meaningful (CT is `scraping`, `legbot_replica` false; no session is open today, so its first run would be a no-op anyway).

## Not authorized by this note
Part 2 without his words; any scrape, archive, load or LegBot run; any other state; any core release or image change; any ddp-sync change. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
