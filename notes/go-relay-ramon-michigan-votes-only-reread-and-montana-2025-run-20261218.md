# GO RELAY (Ramon's own words, quoted; relayed by the PM session): Michigan votes-only re-read and Montana 2025 run. 12-18 ~15:00 UTC (his answers in the PM session's /go pop-ups)

**What he approved, in his own words (selected answers, 12-18 ~14:55-15:00 UTC):**
1. **MICHIGAN votes-only re-read of 1,016 bills** (plan `mi-all-bills-run-plan-20261218.md`; list `mi-votes-only-bill-no-list-20261218.txt`; kind: changes production data): his answer: **"Yes: run when prod's gates pass (Recommended)"**. (His earlier choice of the variant, /ask-me 12-18: "Votes-only: 1,016 bills (Recommended)".)
2. **MONTANA 2025 session by name** (plan `mt-2025-run-plan-20261218.md`, "GO B"; kind: changes production data): his answer: **"Yes: run when prod's gates pass (Recommended)"**.

**What each go covers, and what it does NOT:**
* Michigan: ONE run of the plan in section A (one scrape trigger for Michigan with `sessions=2025-2026 bill_no=<the 1,016 bills>`, or two or three smaller runs if the 1,016-bill list does not fit the cloud task's argument limit: the same list split, nothing else), then the normal load and the pipeline's own archive and LegBot. NOT a full all-bills run, NOT a retry after a block (report and wait), NOT any other state. The plan's gates (section D) and stop rules (section E) stand: prod's read of the 12-18 02:00 Michigan run, a reachability read with 0 REAL blocks (a 404 on an unpublished journal page is not a block), the launch names the newest scrapers image revision (**ddp-scrapers:219 = v222** is the latest active; it carries #681, the 404-is-not-WAF fix), nothing else running for Michigan, no ddp-sync job in the last 10 to 12 minutes, not inside 05:00 to 07:00 UTC.
* Montana: ONE manual run of the 2025 session only (`POST /ddp-sync/v1/trigger/openstates-scrape/mt?sessions=2025`, no `full`, no `skip_people_check`), start between 07:00 and 17:00 UTC (not inside 05:00 to 07:00), gates G1-G4 of the plan (the live scrapers image carries #667 and #674: v222 / ddp-scrapers:219 does; no Montana run in flight; a rollback point recorded; Voatz off), stop if the identical-voter duplicate count goes above 11. It does NOT touch the 2027 session; LegBot and embedding do not run on the 2025 bills (two code guards: SYNC-243, SYNC-267).
* A failed check or a difference from the plan's numbers: **report and wait**; no rollback without his words. Voatz stays off. No emails.
* NOT approved here: any other run, the Virginia or Massachusetts text saves, New Hampshire steps, the South Carolina removals, the people end-date load.

**Context since the plans were written:** the newest scraper image is now **v222 = ddp-scrapers:219 (db 146, ca 109)** (reports `df1aae43`, `a9b217da`, `aaa1a361`; Ramon kept v222 as the newest: his answer "Keep v222 newest; run as scheduled (Recommended)"); the ddp-sync daemon was restarted by Ramon at 14:55:46Z with SYNC-273 (aa09aee5).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
