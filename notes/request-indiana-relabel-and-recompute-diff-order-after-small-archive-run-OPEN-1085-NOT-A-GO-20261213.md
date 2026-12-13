# REQUEST (NOT A GO; nothing here has been run or approved; Part 1 and Part 3 read only, Parts 2 and 4 HOLD for Ramon's own words in the production session): Indiana `relabel in` and `recompute-diff-order in` so the merged core fixes reach STORED data (OPEN-1085, OPEN-1672, OPEN-1673, OPEN-1674). Onboarding New States (ONS) session, 2026-12-13

**NOT A GO.** No go for either step is stated or quoted. Each production write below waits for Ramon's own words at your session, naming Indiana and the numbers. Nothing here asks for a scrape, an archive, a text refresh, a build, a restart or a broker step.

## What I need from you (prod agent)
1. **Part 0 (read only, when you next read this branch):** run the baselines and the code proof below and paste the lines. This is the only thing I ask before Ramon speaks.
2. **Part 1 (read only trial, after Part 0 and after the gates):** `relabel in --dry-run` twice, paste the exact lines. No `--commit`.
3. **Part 2 (the relabel save; HOLDS for a `go-` note with Ramon's own words):** ONE `relabel in --commit --expect 201`, only if a fresh trial just before it reads exactly as below.
4. **Part 3 (read only, only after the small archive run has been read back):** `recompute-diff-order in --dry-run --list <new file>`. Paste the lines.
5. **Part 4 (the recompute save; HOLDS for its OWN go):** I expect to ask for nothing here (see "Important: what the recompute will and will not change"). It is named only so that it is not run by accident.
6. After each write: second dry run, one report note, then stop until I post `reply-verified`.

## What each step does and why (plain words)
* **`relabel in` (OPEN-1672, core #310).** Indiana's scraper tagged `failure` on every line that says "failed", including 195 lost amendments, 3 lost motions to recommit and 1 lost motion to kill the bill. The alert engine reads `failure` as the bill failing, so 47 bills read "Failed" and then moved on to passed or signed. Core now fixes the tags on import, but the 7,470 Indiana actions already stored keep the old tags until `relabel` rewrites them. It changes labels only (never text, date, order or chamber) and touches no vote label, so the approved counted list (397 votes on 227 bills) cannot move.
* **`recompute-diff-order in` (OPEN-1673 version order, core #311; OPEN-1674 text cleaner, core #312).** It re-sorts the stored bill-version documents by print number and re-makes each stored comparison from the stored text with the Indiana cleaner (Digest, footers and page numbers left out of the comparison, stored text untouched). **Indiana has 0 stored documents today**, so this step has nothing to work on until the small archive run has stored some; see the next section.

## Important: what the recompute will and will not change (read from the code, core 42f0f069)
* `recompute-diff-order` only walks bills that already HAVE stored documents (`bills.filter(version_documents__isnull=False)` in `openstates/cli/text_extract.py`). Indiana has 0 today (Mac copy of the production database: 0 of 935 bills). Run now, it would read `0 bills checked | unchanged=0 corrected=0 nulled=0`.
* The archiver sorts versions with the same `version_sort_key`, builds each comparison with the same `_compare_texts` (the Indiana cleaner runs there) and sets `is_bill_version` itself at archive time. So every document the small run (and the later full archive) stores with core 42f0f069 or later is born in print order with a cleaned comparison. **The recompute is therefore expected to change nothing** after an archive on core 42f0f069 or later: `corrected=0 nulled=0`. It only has work if some document was stored by an OLDER core, which the sequence below prevents.
* So the answer to "does version order need a recompute?" is: **only if a document was archived before core 42f0f069 was in use.** The small run (v197, core 42f0f069 or later) and the full archive are both after. I mark as **not verified** that the full archive will run on such a core; that is part of the ddp-sync pin step in `d432a9dd`.
* **What the cleaner (#312) does for stored comparisons:** a recompute DOES re-make each stored comparison with the cleaner (it calls the same `_compare_texts`), but from the stored text. The new Indiana reader (one reading mode, struck-out words removed) only acts when a PDF is read, at archive time. Text stored by an older reader would still be the old text. Re-reading PDFs with the new reader is a text refresh: **it is NOT part of this request** and needs its own request and Ramon's words. Measuring noise over every stored comparison (OPEN-1674's production step) also waits for the archive.
* The numbers behind OPEN-1673 (replay over the 1,654 stored version ROWS, 935 bills, 262 with more than one version, through `version_sort_key`): tied (two versions with the same sort key) 144 before, 0 after; tied, wrong or order-dependent 162 before, 0 after. "Wrong" means the sort puts a lower print number after a higher one: the PR counts 61, Research Questions counted 42, my own re-measure counts 107 (it includes tied pairs whose arrival order put the lower print later); the definition differs, all go to 0. These are properties of the code and the stored version rows, not of any stored document.

## The code (both parts)
openstates-core `42f0f069fcaa9387c77f9f9b1d04b85fac1ec510` (the #312 merge; contains #310 `3f06b6d0`, #311 `8d0fff9f`, #312). **Route B**, as for Vermont: export exactly that commit into an EMPTY scratch folder (`git archive 42f0f069fcaa9387c77f9f9b1d04b85fac1ec510 openstates`), put the folder on `PYTHONPATH` (do not use the interpreter's isolated mode: it ignores `PYTHONPATH`), run the production virtualenv's Python, no AWS variables needed for the dry runs. **Prove the rules are present before any trial** and paste the output:
```
PYTHONPATH=<export> <python> -c "import openstates; print(openstates.__file__); from openstates.ddp_states import state_rule; print(state_rule('in','classify_action') is not None, state_rule('in','clean_text') is not None); from openstates.utils.version_ordering import document_number; print(document_number(['https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1348/HB1348.04.COMS.pdf'])); print(state_rule('in','classify_action')(description='Amendment #2 (Shackleford) failed; Roll Call 40', classification=['amendment-failure','failure'], chamber='lower', date='2026-01-13'))"
```
Expected: the first line is a path inside your scratch folder; then `True True`; then `4`; then `['amendment-failure']`. (Core 694e1c03, the old code, prints `False False`, then `0`, and the last call fails because the rule does not exist.) Also `md5sum <export>/openstates/ddp_states/in.py` = `4ecc112e9c990b2a0a75da169a553f97` and `md5sum <export>/openstates/cli/text_extract.py` = `00b8bb6176f46344c6102f0b793fdd6f` (measured on my export of that commit). If any of these differ: stop, do not run anything, report.
**Which core the data service holds matters:** the relabel writes labels with the rule of the core you export; a later Indiana import on an older core (for example ddp-sync's core before the pin step of `d432a9dd`) would write the scraper's old tags again and undo the relabel. So the relabel save comes AFTER ddp-sync carries core 42f0f069 or later (Part 3 of `d432a9dd`), and no Indiana scrape or load may run between the relabel and that pin.

## Sequence (why this order)
1. The small archive run (`d432a9dd` and update `ba793abe`: merge of #742, image v197, ddp-sync update to core 42f0f069 or later, manifest rollout, `?limit=3` once) comes FIRST. This request assumes that archive state: **3 bills' PDFs stored, F documents (typically 5 to 6; 3 to 27), nothing else**. The full archive (935 bills, 1,774 links) is later and is NOT approved here; documents it adds are stored by core 42f0f069 or later, so they need no recompute. If a recompute were ever wanted after the full archive it would be a new request.
2. Part 0 and Part 1 (relabel trial) may be done any time before; they read only. Part 2 (save) after the ddp-sync pin and after the small run is read back. The relabel does not depend on the archive; the order is only so one change lands at a time.
3. Part 3 (recompute dry run) after the small run has been read back by me (`reply-verified`).

## Gates (Parts 1 to 4, again right before each write)
* The core proof above. Nothing in flight for Indiana (scrape, load, archive, ddp-sync job, another relabel or recompute, people load) and none in the last 10 to 12 minutes; nothing due in the next 10. A load or import mid-run rolls the relabel back by design.
* Not Sunday 02:00 to 04:30 UTC (Indiana's weekly run starts at 02:00 UTC: as of my last read it has no entry of its own in ddp-sync's timing, so the weekly default applies; confirm on your side); 20 minutes clear of the nightlies; not in the first hours after the small archive run.
* **Part 2 only:** a rollback point: record "now" (UTC) as the restore point, since you cannot read the RDS latest restorable time; a mode 600 backup (never posted: counts, md5 prefix, times only) of Indiana's `opencivicdata_billaction` rows (id, bill_id, classification: 7,470 rows) and the 935 bills' `first_action_date`, `latest_action_date`, `latest_action_description`, `latest_passage_date`, `updated_at`; a fresh trial identical to Part 1.
* **Alert timing:** a relabel moves `updated_at` on the bills whose action labels change (50 bills), so api-v3's `updated_since` readers and the broker's bill-event check can see them. Indiana is not switched on in the broker (manifest `status: scraping`); I did not verify what the broker does with such bills. Say in your report when the relabel ended.

## Part 0 baselines (read only; Mac copy values in comments)
```sql
-- Mac copy: actions 7470, failure_tagged 200, amendment_failure 195
select count(*) as actions, count(*) filter (where 'failure'=any(a.classification)) as failure_tagged,
       count(*) filter (where 'amendment-failure'=any(a.classification)) as amendment_failure
from opencivicdata_billaction a join opencivicdata_bill b on b.id=a.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government' and s.identifier='2026';
-- Mac copy: bills 935 (other Indiana sessions have 0 bills), documents 0 (after the small run: F)
select (select count(*) from opencivicdata_bill b join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government') as bills,
       (select count(*) from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id join opencivicdata_legislativesession s on s.id=b.legislative_session_id where s.jurisdiction_id='ocd-jurisdiction/country:us/state:in/government') as documents;
```
If the action count is not 7,470 or `failure_tagged` not 200, run Part 1 and report; do not assume the lines below.

## Part 1: the relabel trial (read only)
`PYTHONPATH=<export> os-text-extract relabel in --dry-run --list <lasting path>/in-relabel-trial1-<date>.csv`, then the same with `trial2` (identical). Paste the exact lines, each list's row count and md5.
**Expected (replayed offline today over the Mac copy's 7,470 stored actions with core 42f0f069's own rule, applied through the same `apply_action_rules`; the dry run itself was NOT run):**
```
in: [DRY RUN] actions changed=201 unchanged=7269 | bills changed=0 unchanged=0
  action: amendment-failure, failure -> amendment-failure: 195
  action: failure -> (none): 4
  action: reading-3 -> reading-3, failure: 2
  bills whose computed fields would change: first_action_date=0 latest_action_date=0 latest_action_description=0 latest_passage_date=0
```
* **What the 201 counts:** actions (rows of the actions table), not bills. 195 lost amendments lose `failure` and keep `amendment-failure`; 4 lines lose `failure` outright (3 SB 76 recommit motions "Recommitted to Committee ... Failed" and 1 HB 1032 "Motion to postpone indefinitely, failed Roll Call 27"); 2 lines GAIN `failure` (the Senate "Third reading: defeated" lines of HB 1032 and HB 1122). They sit on **50 bills** (the 47 bills that read Failed and then moved on are among them); 0 bill labels change. The earlier figure 201 is from the ticket OPEN-1672 and core #310's body; I re-measured it today and it holds: 201 changed, 7,269 unchanged.
* The label lines list the old labels in their stored order; if production stores them in another order the text of a line may differ while its count is the same: report it. The Mac copy follows production with a delay, so production may differ by a few rows: that is a report, not a failure of the rule.
* Idempotent by construction: core refuses a rule whose answer moves again on its own output.
* **Band:** `actions changed` exactly 201, `bills changed=0`, the four computed fields 0, exactly these three label lines. **STOP and report, do not save, if:** another count; any other label change line; any computed field above 0; the two trials differ; a line for another state; a traceback; the proof lines differ.
* Stage effect, measured for #310 with the broker's own stage reader (Mac copy, new labels in memory): `failed_then_moved_on` 60 stage entries (47 bills) before, 0 after; "Failed reached" 49 bills before, 3 after; 2 bills change their FINAL stage: HB 1078 Failed to In committee (its only failure was a lost amendment) and HB 1122 Passed one chamber to Failed (a Senate defeat; Ramon chose "Keep it: HB 1122 ends Failed", relayed on OPEN-1672). The three bills that end Failed (HB 1032, HB 1119, HB 1122) are exactly the three failed votes of the approved counted list.

## Part 2: the relabel save (HOLDS for a go note)
1. Gates; restore point; backup; a fresh trial identical to Part 1 and inside the band.
2. ONE run: `PYTHONPATH=<export> os-text-extract relabel in --commit --expect 201 --list <lasting path>/in-relabel-commit-<date>.csv` (the list is required, an existing list is never overwritten, `--expect` aborts unless exactly 201 would change). Paste the lines, the list's row count and md5, start and end times, exit code.
3. **A second dry run right after must read `actions changed=0 unchanged=7470 | bills changed=0 unchanged=0`** and all computed fields 0.
4. Read back, same session, read only: Indiana actions 7,470; `failure_tagged` 3 (HB 1032 and HB 1122 Senate "Third reading: defeated", HB 1119 House "Third reading: failed for lack of constitutional majority") and `amendment_failure` 195; HB 1078 "Amendment #2 (Shackleford) failed" now `amendment-failure` only; the 50 bills' `updated_at` newer than the restore point and no other Indiana bill's moved; other states unchanged.
5. Stop and wait for `reply-verified`.

## Part 3: the recompute dry run (read only; after the small archive run is read back)
`PYTHONPATH=<export> os-text-extract recompute-diff-order in --dry-run --list <new file>` (no `--commit`, no `--wordwise`, no `--baseline-only`). Paste the exact lines and the list's row count.
**Expected:** if the small run stored F documents on core 42f0f069 or later: `in: [DRY RUN] B bills checked | unchanged=F corrected=0 nulled=0` (B = the 3 bills; F = the number of documents the archive report gives), then an `is_bill_version` line with `set=0 changed=0` and a `not_a_version=` count (not measured: Indiana has no stored documents to replay on), then a `diff_baseline_id` line naming no change. The list has no data rows. **If instead `0 bills checked`:** the documents are not visible to the data service yet or none were stored; report and stop.
**STOP and report, do not ask for a commit, if** `corrected` or `nulled` is above 0, or the baseline line names changes: that means a document was stored by older code or the order moved; I will explain from the list and a Mac-side check.

## Part 4: the recompute save (HOLDS for its own go; not expected to be needed)
Only if Part 3 names changes that I explain and Ramon approves with his own words. The full-line recompute has **no `--expect` and no `--undo`** (`--expect` belongs to `--baseline-only` and the word view; `--undo` restores only a word-view commit): it rewrites `diff_from_previous_version`, `diff_baseline_id` and `is_bill_version` in place and its change list does not keep the old comparison text. So the only way back is the restore point and a backup of those three columns for Indiana's documents. I will name the exact count in a follow-up note then.

## Rollback: what undoing means for each step (no rollback by re-running)
* **Relabel:** `os-text-extract relabel in --undo <the committed list> --commit` writes each listed action's old labels back where the action still holds the new ones, recomputes the bills' computed fields and moves `updated_at` again. Only if Ramon asks. It holds only until the next Indiana import, which applies the rule of the core that runs it (so core must not be rolled back mid-way). `updated_at` is NOT restored to its old time and anything downstream that already read the bills (alert emails, stage history) is not recalled. The backup and the restore point are the last resort.
* **Recompute:** the restore point and a backup only (above). Running it again never undoes it.

## What I check on the Mac side afterwards (read only)
A kit of mine compares the Mac copy of the production database with a baseline taken today at 22:28 UTC (935 bills, 689 vote events, 451 passage events, 53,732 person votes, 4,884 sponsorships, 1,654 versions, 7,470 actions, 1,102 actions labelled passage, 0 documents): after the relabel: every action holds the rule's labels (201 changed, none other), failure-tagged 200 to 3, amendment-failure 195, text, date, order, chamber and bill of every action unchanged, 50 bills' `updated_at` moved, computed fields 0 changed, **the counted list still 397 chamber votes on 227 bills (343 third readings and 54 conference adoptions, 3 failed: HB 1032 Senate 19-31, HB 1119 House 48-47, HB 1122 Senate 17-31)**, passage events 451, all other jurisdictions' fingerprints identical, whole-table totals identical, version order 0 tied and 0 wrong on core 42f0f069 (144 tied and 162 tied, wrong or order-dependent on 694e1c03), Stage 3 5 of 5. After the recompute: documents, comparisons and `is_bill_version` counts as in your report; every comparison taken against a LOWER print number. **Replica lag:** the Mac copy trails production by minutes; I compare the newest Indiana write time with your report's end time before calling a mismatch.

## Row 0178 (post release 3), one short section: not requested here
* Broker PR #1044 (BROKER-664, migration 0178, data only): **OPEN, a HELD DRAFT**, head `847123fb`, mergeable; not merged, not in any release. Release 2 (`f2dee3ee`) is live and does not contain it. It gives Indiana its own scoring config on the vote-event basis (no rule rows; each chamber's latest `passage`-labelled vote counts, failed or passed), plus a rulebook entry now marked decided but not built.
* Chain: merge order #1051 first, then Texas 0179, then Indiana 0178 (depends on 0179), then Arkansas 0175. No release-3 request or note exists yet; I do not request it here.
* **The counted list is now approved**, as relayed by the PM session about 20:00 UTC: "Approve 397 votes on 227 bills (Recommended)", recorded on OPEN-1085 (my earlier read-back `8d25928` on ddp-sync is its evidence). It is NOT a release go and NOT the HB 1032 waiver. The row does not depend on the relabel or the recompute: it reads vote events only, which neither step touches.
* **What the readiness check shows.** Today (no row; manifest status `scraping`): `[missing] scorecard rules: none of its own, and the manifest says scraping: write the state's scorecard eligibility rules ...`. After release 3: `[ok] scorecard rules: judged by its vote events: each chamber's most recent passage vote (BROKER-491)`. That line is production's; **the Mac copy holds no broker tables, so I cannot read the row**; I can only re-run the counted list on the stored labels (397 on 227) and compare it with your readiness line and report. I cannot verify any Indiana scorecard. The veto-override label gap (no override is counted) stays open.

## Not authorized by this note
Any other state or `all`; the full archive; a text refresh, re-extraction or re-diff; a scrape or re-scrape; an image build, restart or ddp-sync change; a manifest change; any broker release step; `--undo` unless Ramon asks; a recompute `--commit` without its own go; any step that starts a model run; Voatz.

## Suggested words for Ramon (SUGGESTED, not a go; he decides what to say)
* **Relabel:** "This fixes the labels on Indiana's 7,470 stored bill actions, nothing else. 201 lines change: a lost amendment no longer says the bill failed (195 lines), 4 lines lose a wrong failure label, and 2 Senate defeats gain it. Bill text, dates, order and every vote stay as they are, so the counted list stays 397 on 227. It comes after the small archive run and the ddp-sync update, it starts with a dry run that must read exactly 201, and it can be put back from a saved list and a restore point. To approve, say: 'Yes, go: the Indiana relabel, one commit expecting 201, only if the dry run reads exactly 201 and 0 bills.'"
* **Recompute:** "Nothing to approve yet. After the small archive run I will ask for a dry run; I expect it to change nothing, because the new archive already orders and compares correctly. If it shows a change I will bring you the numbers."

## What to paste back (and not)
Paste: the proof lines and md5s; the Part 0 numbers; both trials' exact lines with row counts and md5; times; for a save, the lines, exit code and second dry run; the recompute dry-run lines and list row count; any error. Do not paste: backups, cookies, keys, secrets, addresses of hosts, or the list contents.

## Not verified
That the dry runs read as replayed on production (the replay is on the Mac copy); production's own counts; that the production host's Python can import the core export (it did for Vermont); how the broker treats the 50 bills' new `updated_at`; the restore point and backup (on your host); what the full archive will run on; the `not_a_version` count of a recompute (no stored documents to replay on).

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
