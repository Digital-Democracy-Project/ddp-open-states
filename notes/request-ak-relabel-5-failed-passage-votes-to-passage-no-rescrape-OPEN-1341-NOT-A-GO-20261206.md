# REQUEST (Part 3 waits on Ramon's go): relabel 5 stored Alaska "FAILED PASSAGE" votes to passage, with the relabel list, not a rescrape (OPEN-1341, BROKER-719, OPEN-978). 2026-12-06 (Mac side)

**Not a GO.** Parts 1 and 2 are read-only and may run now. **Part 3 (the write) holds until a GO note that names it.**

## What I need from you
1. **Part 1** (read-only): report the numbers and checkout facts below.
2. **Part 2** (read-only): run the relabel tool as a **dry run only** and report its exact output lines.
3. **Part 3** (one write, only after a GO note): apply the reviewed list of **5 rows**, then run the read-back checks.

## Why (plain words)
Ramon decided on 2026-12-06 (via the PM): *"is that failed vote a full chamber up-or-down vote? if so, then it should count. if it's a committee vote or procedural vote, then it shouldn't count"*. I checked all 5 stored Alaska "FAILED PASSAGE" votes on the legislature's own bill pages (BROKER-670 comment 28236): every one is a whole-chamber roll call on the bill or resolution itself, so each should count. Their stored label is empty, so no scorecard rule can see them. Scrapers PR #459 (merged as `7106db94b`; in image v146, tag registered in `f40d29c3`) labels such votes "passage" **when scraped**. The 5 votes are already stored.

## Why the relabel tool and not a rescrape
* Alaska is on **incremental** scraping (manifest `scrape.start_filter: true`, `full_walk: false`): a normal run re-reads only bills that changed since the last run. The 5 bills are done: HCR 12, HCR 7, SCR 15 and SCR 3 are "permanently filed" with nothing after their failed vote, and HB 110 was finished in May. **A rescrape would not touch them**, and a forced full walk of Alaska (21,600 s timeout) is a much bigger operation for a 5-row change.
* `backfill-motion-classification.py` already covers Alaska (it has a motion-rule block) and is the reviewed-list tool earlier requests used (OPEN-627, OPEN-712): a dry run writes a list, `--apply-list --expect N` writes exactly that list, all-or-nothing, and `--undo` puts it back. It changes only `motion_classification`.
* I ran its dry run against the Mac replica with scrapers main `7106db94b` and ddp-open-states main `c42e6b5`. It would change **exactly 5 records, nothing else**: `(none) -> passage` on SCR 15 (Senate, `(S) FAILED PASSAGE Y12 N7 A1 #2060`), HCR 12 (House, `Y23 N16 E1 #1939`), HB 110 (Senate, `Y9 N11 #2837`), HCR 7 (House, `Y21 N19 #1179`), SCR 3 (House, `Y25 N12 E3 #662`). The list is on this branch: `notes/open1341-ak-failed-passage-relabel-list-20261206.csv`, 5 rows, md5 `09477f82365b4bd8db68c40da15bd97a`.
* **Other changes in v146** (not part of this request): the SSCR 1 voting-chamber fix (#458) and the Alaska action-tag fix (#457) also only apply to bills as they are re-read; they need their own re-import request later. Votes scraped after v146 get the new label by themselves.

## What it changes, and what it does not
* Only the empty label on 5 votes becomes "passage". No vote is added, removed or re-ordered, no result changes.
* **Nothing counts anywhere yet.** Alaska has no broker session rows (the broker held 0 Alaska sessions and 0 bills on 2026-12-01), no routing, no scorecards. The votes begin to count only after the broker release carrying migration 0152 (BROKER-719, PR #943) and a backfill, each its own request. Today this is a data fix with no visible effect.
* HB 110's failed vote stays superseded: the Senate's later `(S) PASSED Y13 N7 #2839` the same day is the one that counts (higher journal number wins).

## Part 1: read-only baselines (report all)
1. The production checkout: ddp-open-states HEAD, and the nested `openstates-scrapers` HEAD. **The dry run reads its rule from that nested copy**: it must contain `7106db94b` (`git -C openstates-scrapers merge-base --is-ancestor 7106db94b HEAD`), and `grep -c "failed passage" scrapers/config/motion_classification.yaml` should print **4** (one of them under the `ak` block: `'^\([hs]\) failed passage\b'`). If it does not, **stop and report**; do not pull on your own (I will post a "pull first" request).
2. No scrape, import or ddp-sync job for Alaska running now and none in the last 10 to 12 minutes; avoid Sunday 02:00 UTC onward (every weekly state, Alaska included, starts then) and nightly states' starts.
3. SQL on the production database (expected values are what the Mac replica reads today; production may differ slightly, report what you see):
```sql
select count(*) from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id where s.jurisdiction_id like '%state:ak/%';                       -- Mac: 1077
select count(*), count(*) filter (where result='fail') from opencivicdata_voteevent ve join opencivicdata_legislativesession s on s.id=ve.legislative_session_id where s.jurisdiction_id like '%state:ak/%' and 'passage'=any(ve.motion_classification);   -- Mac: 547, 6
select id, motion_classification, result from opencivicdata_voteevent where id in ('ocd-vote/4db8428f-514b-4c7b-82b1-7933d38a80e5','ocd-vote/82bdc315-bdec-4475-b382-a84fbbad0084','ocd-vote/a22de657-845e-4130-8627-05bd3b9e632c','ocd-vote/a51c2e8f-49cb-4bdf-9d56-4967b638fd4f','ocd-vote/f81d9717-f9c1-4c20-b424-3a8bed435b78');   -- Mac: all five {} and result fail
```
4. Record "now" as the restore point (you cannot read the RDS latest restorable time).

## Part 2: dry run (read-only; write the list outside the checkout)
`python3 backfill-motion-classification.py --jurisdiction ak --dry-run --list <lasting path>/ak-open1341-rds-dry-run.csv`
* **Expect exactly 5 records**, the same 5 vote ids as the list on this branch, each `(none) -> passage`.
* More than 5, or a different set: **stop and report** the lines. Fewer (rows already changed): stop and report. Do not commit.

## Part 3: the write (HOLDS for Ramon's go; a GO note will name it)
1. Copy the list from this branch to the host unchanged (check the md5 above). Do not rebuild it on the host.
2. `python3 backfill-motion-classification.py --apply-list notes/open1341-ak-failed-passage-relabel-list-20261206.csv --expect 5 --list <lasting path>/ak-open1341-committed.csv` (all-or-nothing: a row whose stored label is no longer the list's "old" aborts with nothing written; do not retry with another `--expect`).
3. **Read-back (read-only):** re-run Part 2's dry run and expect **0**. Re-run the Part 1 SQL: expect the 5 ids now `{passage}`, the passage-labelled total **552** (547 + 5, on the Mac numbers; production = its Part 1 count + 5) and the failed passage-labelled count **11** (6 + 5). The Alaska vote total unchanged (1077 on the Mac).
4. **Rollback, only if Ramon asks:** `--undo <lasting path>/ak-open1341-committed.csv --list <lasting path>/ak-open1341-undone.csv`.

## Not authorized
* Any rescrape, full walk, re-import or `recompute-diff-order` for Alaska; any scrape of any state.
* Any other state, `--jurisdiction` other than `ak`, `--result`, `--az-*`, `--nv-*` options, or any other relabel (`os-text-extract relabel`).
* Rebuilding or changing the list on the host; pulling the checkout or nested repos without a request.
* Any manifest, ddp-sync, broker, api-v3 or image change; the broker release (0152) and its backfill are separate requests.

## What I check on the Mac side afterwards
After the replica catches up: the 5 vote ids read `{passage}`, 552 passage-labelled and 11 failed passage-labelled Alaska votes (Mac numbers), 1077 Alaska votes, and I post `reply-verified-...` before anything builds on it.

## Not verified
* Production's Alaska rows (numbers above are the Mac replica's); the production checkout's nested scrapers version (Part 1 item 1 reads it); that the weekly Alaska run did not already re-read these bills (the dry run answers it).
* The vote threshold behind the 4 failed resolutions (Y21 N19, Y12 N7) was not read from the legislature's text. It does not change that they are whole-chamber votes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
