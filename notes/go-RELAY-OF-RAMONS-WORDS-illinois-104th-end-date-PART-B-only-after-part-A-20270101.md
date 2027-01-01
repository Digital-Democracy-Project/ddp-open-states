# GO RELAY (PM, 01-01 ~05:19 UTC), Part B only: RAMON'S OWN WORDS in the PM session (pop-up, /go, 01-01 ~05:20 UTC): **"Approve unconditionally, tonight after the people load"**

This relays Ramon's own approval (PM GO-note exception); it is his go for **Part B of request 253cf1b5 as updated by 78e1f4ae (Illinois 104th end date), nothing else**, and only **after Part A's report note is posted**. The prod agent still checks what is running first and stops and reports on any difference.

## Approved (exactly)
- Broker session table, **one row**: Illinois **104th** end date **2025-05-31 to 2027-01-12**, made with the broker's own `python manage.py onboard_jurisdiction --iso2 IL` (create mode, no Voatz organization id, no `--fetch-reps`): **B1** `--dry-run` first (expect the dry-run lines in 253cf1b5: `would update` sessions 103rd (unchanged dates) and 104th (2025-01-08 to 2027-01-12), totals create 0 update 2), then **B2** the real run. 103rd unchanged; no session created; no type change.
- Ramon's words say **unconditional**: the LegBot fact in 253cf1b5 (the data service's own 104th row already reads 2027-01-12, so LegBot may already consider the 104th open) is for his information and prod's read-only Part 0 report; it does not make this go conditional. Prod still reports what it finds in Part 0 item 4 (any Illinois LegBot run started or paused) BEFORE taking the step, and stops only on the stop rules below.
- **When:** after Part A's report note, in the same quiet window (09:30-11:00 UTC) or when your own gates allow; record the database restore time as "now"; no ddp-sync job in the last 10-12 minutes.

## Stop rules
Anything not on the list, any FAILED item, any type change, any old value different from 103rd 2023-01-11 to 2024-05-24 / 104th 2025-01-08 to 2025-05-31 (re-read in Part 0).

## NOT approved
Part A is a separate go note; any other jurisdiction or session; a scrape, a LegBot run or pause, any Voatz call, a release, a restart.

## Rollback
No undo command: put the 104th end back to 2025-05-31 by hand, on Ramon's own words at prod.

Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
