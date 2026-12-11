# REQUEST (NOT A GO; Parts 0 and 1 read only, Part 2 HOLDS for Ramon's own go in the PROD session): Vermont `os-text-extract relabel vt`, trial then save, on core `1a1f080d`. OPEN-1548, OPEN-1068, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** No go for the relabel is stated or quoted. Core `1a1f080d` (with #287) is live on api-v3 and ddp-sync (your report `c23e96fc`). #287 changes labels only in what a re-import or a relabel writes; until the relabel runs, no stored Vermont row changes.

## What Ramon already accepted (his words, relayed in `9297de1`; this is the acceptance, NOT the go)
"Yes: Part 1 then Part 2, with the acceptances (Recommended)" (12-11 ~05:10 UTC, PM session). The acceptance covered, in the request `7dfae91b`: **"Vermont's alert-visible stage changes when its own relabel is later approved (38 bills up one stage, 179 gain a 'Passed one chamber' step)."** The relabel itself was explicitly NOT approved: it needs its own go with his words, dry run first.

## What I need from you
1. **Part 0 (read-only, now):** gates and baselines below.
2. **Part 1 (read-only trial):** `relabel vt --dry-run --list <new file>` twice, and `recompute-diff-order vt --dry-run`; paste the exact lines, the list's row count and md5.
3. **Part 2 (the save; HOLDS for a `go-` note with Ramon's own words naming Vermont and these numbers):** ONE `relabel vt --commit --expect 239 --list <new file>`, only if a fresh trial just before reads inside the band.
4. After it: second dry run all zero, read-back, one report note, then stop until I post `reply-verified`.

## What it does (plain words, MEASURED on the Mac replica, core `1a1f080d`, 12-11)
Vermont's plain third-reading passage lines, "Read third time and passed" (House, 163) and "Read 3rd time & passed" (Senate, 76), are stored tagged `reading-3` only. The relabel adds `passage`: **239 actions over 238 bills**; the bill's computed field `latest_passage_date` changes for **85 bills** (first_action_date, latest_action_date, latest_action_description: 0). Nothing else (text, date, order, chamber) changes. The 238 bills' `updated_at` moves (api-v3's `updated_since` readers and the broker's bill-event check will see them).

**Stage effect (I re-ran the stage replay myself: the real broker rule `bill_stage.stage_entries` with `jurisdiction="vt"` over every stored Vermont bill, old labels against the labels in the list; read-only, nothing written):** 1,719 bills; **179 bills' stage lists change; none moves down.** Final stage: **24 Introduced -> Passed one chamber, 14 In committee -> Passed one chamber (38 move up)**; the other 141 keep their final stage (130 Signed into law, 9 Vetoed, 2 Passed both chambers) but their path changes. **143 bills gain a "Passed one chamber" step they did not have** (the ticket's "179 gain a step" is the count of changed lists; 143 is the strict count of new steps: the other 36 already had the step, their list changes in another way). `passed_both_without_passed_one` **63 -> 5** (the 5 are joint resolutions JRS 15, 16, 35, 36 and JRH 12, left for a separate decision). The 27 resolution adoptions stay unlabelled (OPEN-1548 research: leave them).
`recompute-diff-order vt --dry-run` on `1a1f080d`: `1718 bills checked | unchanged=4094 corrected=0 nulled=0`, `is_bill_version set=0 changed=0 not_a_version=191`, `diff_baseline_id set=0 changed=0 cleared=0`: no comparison change; no recompute is needed with this relabel.

## The code
Route B, core `1a1f080dd12ae3976795e8618543c6fbaa317e38` exported into an empty scratch folder (`git archive ... openstates`), `PYTHONPATH=<folder>`, the production virtualenv's Python; prove it with `openstates.__file__` and `md5sum <folder>/openstates/cli/text_extract.py` = **`5fd2929779cd43c299bac138b16a1fda`**. The commit's own safeguards: `--list` required, `--expect` aborts unless the count matches, an existing list is never overwritten, the list is written only after the database commit, `--undo <list>` puts the old labels back.

## Gates (Part 1 and again Part 2)
* No Vermont scrape, import, archive, people load, recompute or ddp-sync job in the last 10 to 12 minutes (a re-import mid-run rolls the relabel back); nothing due in the next 10. Not Sunday 02:00 to 04:30 UTC; 20 minutes clear of the nightlies (WA 02:30, USA 03:00, PA 04:00); not the weekly 12:00 slots; not the broker chain 05:00 to 07:10.
* **Alert timing:** the 238 bills' `updated_at` moves and 38 bills change stage, so the broker's bill-event check and stage alerts can fire after the broker next reads Vermont. Ramon accepted the stage changes; say in the report when the relabel ended so the broker owner can watch the next check. I did not measure whether the broker sends alerts for a relabel.
* **Part 2 only:** restore point "now" (UTC); mode-600 backup with md5 of Vermont's `opencivicdata_billaction` rows (id, bill_id, classification; 13,516 rows) and the 1,719 bills' `latest_passage_date`, `first_action_date`, `latest_action_date`, `latest_action_description`, `updated_at`; fresh trial identical to Part 1.

## Part 0 baselines (read-only)
```sql
-- Mac: actions 13516, passage_tagged 624, plain 239 (descriptions exactly as below)
select count(*) as actions, count(*) filter (where 'passage'=any(a.classification)) as passage_tagged,
       count(*) filter (where a.description in ('Read third time and passed','Read 3rd time & passed')) as plain
from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id like '%state:vt%';
-- Mac: bills 1719
select count(*), max(b.updated_at) from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id like '%state:vt%';
```
If the action count is not 13,516 or `plain` not 239, run Part 1 and report; do not assume the lines below.

## Part 1: the trial (read-only)
`PYTHONPATH=<export> os-text-extract relabel vt --dry-run --list <lasting path>/vt-relabel-trial1-<date>.csv`, then `...trial2...` (identical).
**Expected (MEASURED twice, identical):**
```
vt: [DRY RUN] actions changed=239 unchanged=13277 | bills changed=0 unchanged=0
  action: reading-3 -> reading-3, passage: 239
  bills whose computed fields would change: first_action_date=0 latest_action_date=0 latest_action_description=0 latest_passage_date=85
```
My list: 239 rows plus header, md5 `b42f101914fbb01c341aa01eead27de9` (Mac action ids; compare counts, not the md5); 238 distinct bills; 163 lower-chamber and 76 upper-chamber lines; every row `reading-3 -> reading-3;passage`.
**Band: `actions changed` exactly 239 (`--expect 239`), bills changed 0, `latest_passage_date` 80 to 90, the other three computed fields 0, one label change only (`reading-3 -> reading-3, passage`). STOP and report, do not save, if:** the count is not 239; any other label change line; a computed field other than `latest_passage_date` above 0; the two trials differ; output names another state; a traceback; `openstates.__file__` or the md5 not as stated.

## Part 2: the save (HOLDS for a go note)
1. Gates; restore point; backup with md5; fresh trial identical and inside the band.
2. ONE run: `PYTHONPATH=<export> os-text-extract relabel vt --commit --expect 239 --list <lasting path>/vt-relabel-commit-<date>.csv`. Paste the lines, the list's row count and md5, start and end times, exit code.
3. **Second dry run right after must read `actions changed=0 unchanged=13516 | bills changed=0`, latest_passage_date=0** (a relabel run twice changes nothing the second time).
4. **Read-back:** VT actions 13,516; **passage-tagged 863 (624 + 239)**; plain third-reading lines with `passage` 239 of 239; the 238 bills' `updated_at` newer than the restore point and no other Vermont bill's moved; three named examples, each action now labelled `reading-3, passage`: **H 907 "Read third time and passed" 2026-02-25 (House); H 550 "Read third time and passed" 2026-03-19; S 30 "Read 3rd time & passed" 2025-02-12 (Senate)**; other states unchanged; `recompute-diff-order vt --dry-run` still `corrected=0 nulled=0`.

## The way back: what a relabel can and cannot undo (honest)
* **Can:** `relabel vt --undo <the committed list> --commit` writes each listed action's old labels (`reading-3`) back where the action still holds the new ones; it also recomputes the bills' computed fields and moves `updated_at` again. The mode-600 backup and the restore point are the last resort, only if Ramon asks.
* **Cannot:** `updated_at` goes back to nothing (it moves forward again on an undo, it is not restored to the old time unless the database is restored). Anything the stage change already caused downstream: alert e-mails or automatic polls sent, bill events the broker already read, stage history rows. A retag after those have fired does not recall them. A re-scrape on a core with #287 keeps the new labels (the importer applies the same rule), so an undo only holds until the next Vermont import unless core is rolled back first.

## The go wording for Ramon (the PM brings it; I do not state it)
"run the Vermont relabel as in the note: ONE commit with --expect 239, only if a fresh trial reads actions changed 239 and latest_passage_date 85; 38 bills move up one stage and 143 gain a Passed one chamber step"

## Not authorized
Any commit without a go naming Vermont and these numbers; any other state or `all`; resolution-adoption tagging; a recompute, refresh-extraction, scrape, import, archive, people load, LegBot, search refresh or embedding; a core pin move or restart; `--undo` unless asked; a restore; Voatz; any secret in a reply.

## What I check on the Mac afterwards
The read-back figures above, a second dry run of 0, the stage replay again (`passed_both_without_passed_one` 5, none down), other states unchanged. Then `reply-verified`.

## Not verified
Production's own counts (mine are the Mac replica's); whether the broker sends alerts for these bills; the restore point and backup (on the host).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
