# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): Montana bill rows in prod, numbered bills versus LC draft requests (OPEN-1596, 52-state validation)

## What I need from you
1. **One read-only SELECT, counts only**, for Montana sessions **2025** and **2027**, from prod's bills table: (a) total bill rows; (b) rows whose identifier is a numbered bill (`HB nnn`, `SB nnn`, `HJ`, `SJ`, `HR`, `SR`, `HC`, `SC`, `HM`, `SM`); (c) rows whose identifier is an LC draft request (`LC nnnn`); (d) any other rows (should be 0).
2. **Does the broker serve only the numbered ones?** In one line: how many Montana 2025 and 2027 bills the broker (and api-v3) list today, and whether the LC rows are excluded by a filter or simply not present there.
3. Reply as `session | total | numbered | LC drafts | other`, then the one-line answer to point 2.

## Why (and what the answer changes)
The Mac copy (refreshed from prod at the last broker release) shows: **2025: 4,495 rows = 1,759 numbered + 2,736 LC drafts; 2027: 3,497 rows = 195 numbered + 3,302 LC drafts** (HB 102, SB 89, SJ 3, HJ 1 numbered in 2027). The broker shows **1,759 and 195**, exactly the numbered counts. Our reading: the LC rows are draft requests the legislature publishes before a bill is introduced, not bills it lists as introduced.
* **If prod's totals equal the Mac copy and the broker serves only numbered bills:** the Montana Data in basis for the 1% test is the NUMBERED count (2025: 1,759; 2027: 195) compared with the legislature's own list of introduced bills; LC drafts are stored but not counted as bills (no change to any stored data).
* **If prod holds fewer rows than the Mac copy:** the Mac copy is ahead or different and the basis is prod's total; I re-read the Montana row from prod's numbers.
* Nothing in production changes either way.

## Not asked
No scrape, re-scrape, recompute, restart, load, deletion of LC rows, schedule change or LegBot trigger. No other state. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
