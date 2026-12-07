# REQUEST (NOT A GO; Part 3, the only write, holds for Ramon's own go note): relabel 15 stored Maine votes to passage from a reviewed list, no rescrape (OPEN-1359, OPEN-672). 2026-12-07 (Mac side, Onboard New States, pass c)

**No go has been given. I am not quoting one.** Ramon's earlier words (12-07: "Yes, count all 1,067", "Yes, count it" on the engrossed-evidence call) approved the vote list and the rule; they are **not** a go for this production step. **Parts 1 and 2 are read-only. Part 3 runs only under a go that Ramon gives in your own session and that names this note.** If no such go exists, stop after Part 2 and report.

## What I need from you
1. **Part 1 (read-only):** run the baseline SQL below on the production database and paste every line.
2. **Part 2 (read-only, nothing saved):** prepare the throwaway copy and run the list tool as a dry run on the reviewed list; paste its exact lines.
3. **Part 3 (one write, ONLY after Ramon's own go naming this note):** apply the reviewed list of **15 rows**, then run the read-back.

## Why (plain words)
Maine's votes only count on a scorecard when each carries a "passage" label. 14 of the 18 Maine bill-chambers whose recorded whole-chamber vote had no label can be labelled from evidence (the bill's own docket for that chamber and day, or the text "FINAL ENACTMENT" / "OTP-AM BY CA"); 4 stay unlabelled on purpose (no evidence of direction). The scraper fix is merged (openstates-scrapers #464, `0f5d3e4c`, head `9144cd97`) and is in scrapers image **v151** (task definitions ddp-scrapers:148, ddp-scrapers-db:75, ddp-scrapers-ca:38, core `fec877eb`; your report `8d61087`). **v151 labels votes only when they are scraped.** The 1,575 stored Maine votes were scraped earlier, so they keep their old labels until something rewrites them. Tickets: OPEN-1359, OPEN-672, epic OPEN-146; Ramon's rule BROKER-631; direction marker BROKER-564.

## Why a reviewed list and not a rescrape, and not the tool's own Maine dry run
* **A Maine rescrape** (`me?full=true&sessions=132R1,132R2,132S1`, about **6.2 hours**, 22,407 s on 11-26) would re-read 2,451 bills to change 15 rows. It would give the same 15 changes (I replayed the real #464 code on every stored vote) and nothing else, but costs a long run and the lock for Maine for a 15-row change. The weekly Sunday run is not shown to re-read these old-session rows (not verified), so I do not rely on it; if it does re-read them on v151 it writes the same 15 labels, so the order of the two does not matter.
* **`os-text-extract relabel me`** relabels bill *actions* (core `ddp_states/me.py`), not vote events. It is the wrong tool; do not use it.
* **TRAP, do not run `backfill-motion-classification.py --jurisdiction me` as a plan to write.** It classifies from the motion text alone, and Maine's labels come partly from scraper code (the "RECEDE AND CONCUR" rule and the Ought to Pass report rule, plus the docket reading). I ran its dry run on the Mac replica with scrapers `0f5d3e4c`: it would plan **734 changes: 623 `passage -> (none)`, 110 `amendment -> (none)`, and only 1 `(none) -> passage`.** Applying that would wipe the labels that make Maine's votes count. Only the **reviewed list below** is applied, with `--apply-list`, which does not classify (the Alaska precedent, OPEN-1341: your report `b8edeee`).
* The tool changes only `motion_classification`, all or nothing: a row whose stored label is no longer the list's "old" aborts the run with nothing written; `--undo` puts the list back.

## The list (on this branch)
`notes/open1359-me-label-list-20261207.csv`, **15 rows, md5 `36b0ac6a926a0e16abe2da285797bfaa`**, built on the Mac from the Mac replica's 1,575 stored Maine vote events and their bills' dockets, through the real #464 functions (`vote_classification`, `label_report_votes`) at `0f5d3e4c`. Every row is `(none) -> passage`. They are: LD 1498 (Senate 2025-06-16), LD 161 (Senate 02-12), LD 916 (Senate 04-06), LD 364 (Senate 04-02), LD 2173 (Senate 04-13), LD 128 (Senate 02-12), LD 2149 (Senate 04-06), LD 524 (Senate 02-10), LD 209 (Senate 2025-02-11), LD 1893 (Senate 04-08), LD 2127 (Senate 02-24), all "ACCEPT REPORT" or "ACCEPTANCE OF REPORT"; LD 1587 (House 02-24, `OTP-AM BY CA "A"`), LD 2066 (House 03-05, `AC OTP-AM BY CA "A"`), LD 2059 (House 03-03, `OTP-AM BY CA "A"`); LD 1705 (House 2025-06-11, `FINAL ENACTMENT`). 14 passed, 1 failed (result is not changed). **Do not rebuild or edit the list on the host.**
The replay reproduces the PR's own numbers exactly: passage-labelled **1,175 -> 1,190**, unlabelled **290 -> 275**, amendment **110 -> 110**, yes-is-against marks **382 -> 382** (no mark appears or goes), **0 labels lost**, no bare "Ought Not to Pass" vote exists in the data.

## Code and image facts (read-only, report)
* Image v151 is only the reason the fix exists; **the apply does not need it** (no scrape runs). Please confirm, read-only, that ddp-scrapers:148 / ddp-scrapers-db:75 / ddp-scrapers-ca:38 are ACTIVE (your `8d61087` asks for it too).
* The tool and its scratch copy: the production checkout's tools read the nested `openstates-scrapers`; **do not pull it.** As for Alaska (Option B): a throwaway worktree of ddp-open-states HEAD, with `openstates-scrapers` at **`0f5d3e4c0818fc5b4b8ec75f7e22511d8c7d526a`** extracted into it (`git -C <nested> fetch origin` then `git -C <nested> archive 0f5d3e4c | tar -x -C <scratch>/oo/openstates-scrapers`); delete the scratch copy afterwards. Prove the rule is present: `grep -cF "(final )?enact" openstates-scrapers/scrapers/config/motion_classification.yaml` prints at least 1 and `grep -c "label_report_votes" openstates-scrapers/scrapers/me/bills.py` prints **2** or more. (The apply itself reads neither; this keeps the dry run honest.)

## Part 1. Read-only baselines (report all; expected = the Mac replica of 12-07, production may differ slightly: tell me any difference)
Gates: no Maine job or ddp-sync job running and none in the last 10 to 12 minutes (a state has one run at a time); **not at or after Sunday 02:00 UTC (12-13)**, and not at a nightly state's start (WA 02:30, USA 03:00, PA 04:00; read ddp-sync `openstates_scrape.timing`). Record "now" as the restore point (you cannot read the RDS latest restorable time).
```sql
-- Q1 Maine vote events by session            Mac: 132R1 85, 132R2 419, 132S1 1071 (total 1575)
select s.identifier, count(*) from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id where s.jurisdiction_id like '%state:me/%' group by 1 order by 1;
-- Q2 passage-labelled, of which failed, and amendment, and yes-is-against marks    Mac: 1175, 193, 110, 382
select count(*) filter (where 'passage'=any(ve.motion_classification)), count(*) filter (where 'passage'=any(ve.motion_classification) and ve.result='fail'), count(*) filter (where 'amendment'=any(ve.motion_classification)), count(*) filter (where ve.extras->>'ddp_yes_is_against'='true') from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id where s.jurisdiction_id like '%state:me/%';
-- Q3 the 15 ids: all stored as an empty array (not NULL)      Mac: 15 rows, all {} ; result pass 14, fail 1
select ve.motion_classification, ve.motion_classification='{}' as empty, ve.result, count(*) from opencivicdata_voteevent ve where ve.id in ('ocd-vote/869514d0-af5c-433a-aa6d-c237dfa8bcee','ocd-vote/978d0a7d-7b9b-4933-a0b0-4d35dc8a0175','ocd-vote/83f413c8-5637-44f1-bea8-e4c0dce6dcaf','ocd-vote/64a327df-38ff-40a3-bf98-109aeffecabf','ocd-vote/c61beb11-1235-4678-b37f-ca5beff7c4dc','ocd-vote/37969338-1d1f-4c8a-b266-e6a53fb1cf3c','ocd-vote/84920698-aa7a-4979-9682-75d5e9847f0d','ocd-vote/1aee8b74-04ea-43b9-ad5e-5b18f45d97e3','ocd-vote/bf7fdd4b-6e62-419b-be79-7075e9ad9163','ocd-vote/a8d0cab1-cf52-4d42-a4b3-edb7b97e81ad','ocd-vote/7f59d0b3-bb3f-401c-aa14-2f76d1193447','ocd-vote/0f011c20-22cf-400f-9032-0adb83d839f7','ocd-vote/645b61e2-58a3-4862-801c-4357064ada8b','ocd-vote/0f7a6997-5630-4f07-b279-6d36ba92c251','ocd-vote/13372f65-79f5-4460-9e49-121effc120cf') group by 1,2,3;
```

## Part 2. The tool on the list, saving nothing (read-only; from the scratch copy)
`python3 backfill-motion-classification.py --apply-list <scratch>/open1359-me-label-list-20261207.csv --expect 15 --dry-run --list <lasting path>/me-open1359-dry-run.csv` (copy the list unchanged from this branch; check the md5 above).
* **Expect:** `15 changes read from ...`, then lines that sum to 15, each `(none) -> passage`, then `Dry run complete. Would update 15 records.` Paste every line.
* Anything else (a different count, an "aborted"): **stop and report; do not continue to Part 3.** **Never run the tool with `--jurisdiction me` and no list**: see the trap above.

## Part 3. The write (HOLDS for Ramon's own go note naming this request)
1. From the same scratch copy: `python3 backfill-motion-classification.py --apply-list <list> --expect 15 --list <lasting path>/me-open1359-committed.csv` (all or nothing; if it aborts, do not retry with another `--expect`; report).
2. **Read-back (read-only), expected on the Mac numbers (production = its Part 1 figure plus the stated change):** Q1 unchanged (1,575; 85 / 419 / 1,071); Q2 **1,190 / 194 / 110 / 382** (passage +15, failed passage +1, amendment and marks unchanged); Q3 all 15 ids now `{passage}`, results unchanged (14 pass, 1 fail); do not run the apply again (the list's guard would abort it: the stored labels are no longer the list's "old"); Q3 is the proof.
3. **Rollback, only if Ramon asks:** `--undo <lasting path>/me-open1359-committed.csv --list <lasting path>/me-open1359-undone.csv` (its own go).

## Not authorized
* Any rescrape, full walk, re-import or refresh of Maine or any state; any `recompute-diff-order`, `refresh-extraction` or `os-text-extract relabel`.
* `backfill-motion-classification.py` with `--jurisdiction` (any state) or any option other than `--apply-list` / `--dry-run` / `--expect` / `--list` on the reviewed list; any other list or state; editing or rebuilding the list on the host.
* Pulling or changing any checkout (the production checkout, the nested scrapers, core, api-v3); any manifest, ddp-sync, api-v3, broker or image change; `replica_routing`, `legbot_replica`, VoteBot's state list.
* Any write to the broker, including `backfill_eligible_for_scorecard` and `validate_scorecards` (the broker holds 0 Maine motions; nothing counts yet: see Not verified).

## What I check on the Mac side afterwards
After your report and once the replica has caught up: Q1 to Q3 against the expected lines; the broker's own scorecard function over the 1,575 stored rows (counted bill-chambers now **1,067**; **derived expectation 1,081** = 1,067 + the 14 bill-chambers that had no counted vote, LD 1587 already counted through a later vote; this 1,081 is my arithmetic, not a measured figure, and I will measure it); bill-chambers with two or more counted votes on one day stay 0; govbot Tier 1 unchanged (2,451 = 2,451); then `reply-verified-me-relabel-OPEN-1359-20261207.md`. You do nothing further after your read-back report.

## Not verified
* Production's Maine vote rows (the numbers above are the Mac replica's, which the ticket says match: 1,575).
* Whether the nested checkout's rule files matter: the apply does not read them; the dry run in Part 2 reads them only to import.
* Nothing counts anywhere until a Maine bill is tracked (the broker holds 0 Maine motions; `/api/jurisdictions/` lists no Maine row, your `f698974`). This relabel is data preparation so the first poll uses the right vote list.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
