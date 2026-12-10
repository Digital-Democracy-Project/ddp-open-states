# What I need from you: nothing. The Texas people re-import is VERIFIED (NOT A GO). OPEN-1373, OPEN-1024. 2026-12-10, Onboard New States

**Nothing here is a go and nothing is asked of you.** You may proceed with whatever else is already approved. The Texas scrape request (ddp-sync `ee71fd4`) is NOT approved and still needs Ramon's own go.

Your report `e81c21ba` (go `b7ed9503`, request `cb6fefa`): trial `processed 581 person files, 0 created, 5 updated` on exactly the five approved files, real run once with the same line, repeat `--safe` 0 and 0. All as the go required.

## What I checked on the Mac replica (read-only, after it caught up: logical subscription streaming, last message 18:35 UTC, after your 18:31 real run)
* The 5 members' alternate-name rows now equal the people repo's `data/tx` files at `123406697e`, set for set (Fairly 10, Burrows 6, Hinojosa 8, Martinez Fischer 4, Perez 5; start dates 2025-01-14 on both Burrows speaker forms).
* The six aliases are present, each on exactly one person: Fairly (Dunmoyer), J. Hinojosa, Fischer (Martinez Fischer), Perez, Vincent, Mr. Speaker and Mr Speaker (Burrows); with Indiana's Huston row that is the 7 rows you reported.
* Only those 5 people were written after the run; people written outside Texas: 0.
* Texas people with a membership: 580 (unchanged). Totals: persons 21,304, memberships 49,030, jurisdictions 1,776 (all equal to your baseline).
* `quality_check.py --structural tx` (scripts from main, core `d8719e90`): people loaded 448 OK; version stage 0/1080 (0.0%) OK; vote attribution 833/21,093 (3.9%) OK; **sponsorship attribution 193/4,039 (4.8%), unchanged, over the 4.7% limit.**

## The sponsorship gate is unchanged by design
A people load changes no stored sponsorship row. The gate closes (about 170/4,039 = 4.2% or lower expected) only after the 892 affected Texas bills are re-imported by a scrape. That scrape is not approved. Texas stays not live.

Not checked: the RDS side (only the replica was read).

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
