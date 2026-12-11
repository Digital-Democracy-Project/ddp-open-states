# REQUEST (NOT A GO; a normal single scrape needs no go under Ramon's 12-10 rule, but this note names exactly what runs): ONE California scrape of session 20272028, then its archive, on the image that carries the three vote-label fixes (OPEN-1066; fixes OPEN-1549, OPEN-1554, OPEN-1555)

Written by the Website Upgrades session, 2026-12-11, from facts note `0501ead5`. No hostnames or secrets. Not a go.

## What I need from you
1. Check the gates in Part A; if any fails, stop and report.
2. Run **ONE normal California scrape, session 20272028 only, then its archive** (Part B). No retry, no flags, no full walk. Stop on the first 403 or 429.
3. Report the exact image line and the end counts in Part C.

## What this does and why, in plain words (and what it does NOT do)
California holds three vote-label defects found on the real 2025-26 session loaded into a throwaway copy on the test machine (OPEN-1066, Ramon's Option B): second-house "Consent Calendar Second Day" floor votes not labelled passage (OPEN-1549, 391 votes, explains 336 of 1,832 signed AB/SB bills showing floor passage in one chamber only); committee "Be adopted. To third reading" votes on resolutions labelled passage (OPEN-1554, 260 votes on 243 resolutions); "3rd Reading ... Reconsider" re-votes labelled passage (OPEN-1555, 26 votes on 24 bills). All three are fixed in the scrapers fork and need a new image to take effect.

**What production holds today (MEASURED on the Mac copy, 12-11):** only session 20272028: 126 bills, 133 versions, 7 vote events, 393 people. The 2025-26 session is NOT stored in production (Ramon, 12-08: history "not now"). **None of the 7 stored votes is touched by the three fixes** (3 "W/O REF. TO FILE" stay unlabelled; 4 "... Third Reading" stay passage; none says Consent Calendar Second Day, Be adopted or Reconsider). So this scrape is expected to change about **no labels and almost no data** (the Legislature reconvenes 2027-01-04; govbot's copy synced 12-11 00:11Z also holds exactly 126 bills and the same 7 votes).

**What it saves:** (a) proves the new image works for California's own task family on real production input before 2027-01-04; (b) means the first scrape after the Legislature reconvenes already labels votes with the fixed rules (no later re-label step); (c) refreshes the few action lines that change. It is cheap and changes nothing the public sees (California is not switched on).

**Does the old data need re-labelling? No.** Nothing stored in production carries a wrong label from these three defects (checked above). If 2025-26 is ever loaded into production it is a fresh load on the fixed image, so no backfill is needed.

**The Option B numbers are NOT expected from this run.** The 2025-26 re-measurement (acceptance 3 of OPEN-1549, and the 260 and 26 counts) is done on the test machine copy: the Project Manager's machine reloads 2025-26 with the fixed scrapers, and I re-run the same read-only measurements there. It needs no production step.

## Code (the exact image)
Scrapers image **v180** (facts note `0501ead5`): `ddp-scrapers:177` / `-db:104` / `-ca:67` (California image `ca-v180`), scrapers commit **ecd68b48b5f91c866c3e13abfd565cd24363379c**, recorded core **9138282007c13c00449a3a7b4463890a842051ee**. It must contain: openstates-scrapers #546 (merge `39c43254`, OPEN-1549), #548 (OPEN-1554, merge `027268a0`), #549 (OPEN-1555, merge `ecd68b48`). **Stop if the image line does not show these (scrapers `ecd68b48` and core `9138282`).**

## Part A: gates (read-only, before the run)
1. The code is what this note says (image line above).
2. Nothing in flight for California: no scrape, archive, LegBot, recompute, load or restart; no ddp-sync job in the last 10 to 12 minutes; not within 90 minutes before Sunday 02:00 UTC (California has no timing entry: it runs by hand; a state has one run at a time, a second trigger answers 409).
3. Record "now" as the restore point (the host cannot read the RDS latest restorable time).
4. Baselines (read-only, counts): California session 20272028 bills, versions, vote events, documents, people with a California membership; and the whole-table totals, so the Mac check can show only California changed. Expected from the Mac copy at 12-11: 126 / 133 / 7 / 133 documents saved with text / 393.

## Part B: the run
ONE normal California scrape, session 20272028, then its archive. The first `scraper image:` line must show scrapers `ecd68b48` and core `9138282`. **Stop rules (stop and report, do not continue, do not retry):** any 403 or 429 from the legislature's download host; the image or commit line not matching; a traceback; the bill count below 120 or the vote events below 7; any archive error; a ddp-sync job starts for California meanwhile.

## Part C: what to report
The exact image line; scrape ok or not; bills, versions, vote events, people loaded, documents saved and any error counts; archive finished; the LegBot step as it stands (California is not switched on: none expected). **Expected:** 126 or a few more bills (anything filed since 12-10), 133 or a few more versions, 7 or more vote events, 393 people, archive 0 errors.

## Not authorized
Any other state; the 2025-26 session or any older year; a full walk or any option flag; a manifest change, switch-on or `replica_routing`; a people reload; a recompute or refresh-extraction commit; a LegBot request; any production-database write other than this scrape's own load.

## Checks I make on the Mac afterwards (replica lags about 30 minutes)
1. California counts equal your report; the 7 vote events keep their labels (3 unlabelled, 4 passage); other states' counts unchanged and whole-table deltas equal California's.
2. Stage 3 `quality_check.py --structural ca` (limits 4.7% and 5.5%; expected unchanged: people 393, version stage 0 of 133, vote attribution 0 of 436, sponsor attribution about 2.7%) and govbot coverage `--coverage ca 20272028` (expected 516 of 517, 0 failures, the one skip by design).
3. Stage order stored oldest first; documents all with text (133, none empty).
4. The 2025-26 re-measurement (OPEN-1549 acceptance 3, OPEN-1554, OPEN-1555) is a separate Mac-side step on the throwaway copy; I will post it on those tickets.

Tickets: OPEN-1066, OPEN-1549, OPEN-1554, OPEN-1555.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
