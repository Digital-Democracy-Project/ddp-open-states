# REQUEST (NOT A GO; nothing here is authorised yet): Florida rescrape of 4 bills once an image with scrapers #469 is live (OPEN-1365, OPEN-1076). 2026-12-09 (Votebot Upgrades session)

**No go is given.** Ramon's answer on SB 7040 (2026-12-09, relayed by the PM) was a question, not a go: "don't we have the ability to scrape a single bill?" It chooses the way (rescrape the affected bills; no restore from govbot, no tally-only row). The scrape itself waits for his own go that names the four bills below. This note is so the prod agent can check the plan and get ready.

## What I need from you (read-only until a go note exists)
1. **Check the gate:** the scrapers image now registered carries openstates-scrapers #469 (merge `d6b35b27`; the function `_vote_pdf_stamp_matches_table_row` exists in `scrapers/fl/bills.py` inside the image). Say which image tag and task-definition revision and how you proved it. If no image carries it, stop: nothing below runs.
2. **Check the trigger and the window:** nothing running for Florida (a Florida run in progress answers 409), not Sunday from 02:00 UTC, not Florida's own nightly start, and no ddp-sync job in the last 10 to 12 minutes. Report the time you read it.
3. **Hold for a go note** that names these four bills. Do not run before it.

## Why
Florida's Senate site reuses one vote file for two votes on a bill. SB 7040's Third Reading (2026-02-11, 29-10) lost its tally and the stored row shows the March vote under February's date. #469 skips the wrong-date row, so a rescrape after the image brings the real Third Reading back where the site still has it. Of the four bills the replica shows, the site may no longer hold the file for the earlier vote; then the earlier row stays missing and the result says so (see "What to read back").

## The four bills (Florida scraper's single-bill filter, `bill_no`, comma-separated per session)
| Session | Bills |
|---|---|
| `2026` | SB 7040 |
| `2026E` | SB 2506E, SB 2508E |
| `2023` | SB 360 |

## The trigger (the same one used for earlier single-bill runs: a ddp-sync trigger on the Fargate path)
`POST /ddp-sync/v1/trigger/openstates-scrape/fl` with `sessions` carrying one entry per session, each entry a session code then `key=value` pairs:
- `2026 bill_no=SB7040 full=true`
- `2026E bill_no=SB2506E,SB2508E full=true`
- `2023 bill_no=SB360 full=true`
(three collections, one per entry; the pipeline then archives and, because Florida is live, may trigger LegBot as for any run.)

Limits I read in the code (scrapers `scrapers/fl/bills.py`, main `a5c3d891`), so you are not surprised:
- The filter matches each bill's id with spaces removed and upper-cased (`SB7040`, `SB2506E`). The `E` suffix spelling for the 2026E bills I have **not** seen on the site; if a requested number is not found the scraper **logs a warning ("Requested bill_no '...' not found") and does not widen to the whole session**. That warning is a result to report, not a reason to retry.
- It still walks the whole session bill list pages (cheap) and fetches only the matched bills' pages.
- `start=` is still applied inside the Florida scraper when set, so a bill with an old last-action date could be skipped; `full=true` removes `start=` (as in the collector's own usage). Please confirm `bill_no` plus `full=true` reached the scraper in the log.
- The importer replaces a seen bill's vote events that are not yielded again, so the stale wrong row goes away on its own for a bill that is scraped. Nothing is hand-edited.
- Florida's WAF: a run that is blocked backs off after consecutive failures; if it gives up, that is the result.

## No retry
If any of the three collections fails, times out or is blocked: **do not retry and do not re-trigger**; leave the do-not-retry flag as the collector sets it, stop, and report the exact log lines. A retry is a new request from me and a new go.

## What to read back (I check the same on the Mac replica after the sync)
Per bill, from the run log: bills matched (expect 4 of 4), any "not found" warning, vote events yielded and any "vote PDF stamp does not match" skip warning, rows imported, the run's start and end (UTC). **Expected for SB 7040:** the 2026-02-11 Third Reading (29-10) comes back **only if the site still serves its vote file**; the 2026-03-13 Returning Messages (29-7-3) stays; the bill shows 8 votes where it showed 7. If the site no longer serves the February file the bill stays at 7 and the log says the PDF is missing or skipped; that is not a failure of the rescrape, and Ramon decides the next step (this note does not restore anything). Expected for the other three bills: the same pattern, or no change.

## Rollback
No data is deleted by hand. The rescrape only replaces the vote events of the four bills it saw. If the result is worse than before (a bill loses a vote it had), the first remedy is a corrected rescrape of the same list on a new go, not a restore. Recording a restore point (the time before the run) is still wanted, as in earlier runs.

## Not authorized (do not do)
Any other state or session; a whole-session or whole-chamber Florida scrape; a retry; a restart or deploy; an image build; any `recompute-diff-order` (Florida's `--commit` is a separate request after the #255 image); a manifest pull; any hand edit of a vote row; restoring votes from govbot; anything beyond the checks in "What I need from you" until a go note exists.

## What I check afterwards (Mac side)
Counts of Florida vote events for the four bills before and after on the replica, SB 7040's two Senate rows with their own tallies and dates, and `quality_check.py --coverage fl 2026` (expected: the SB 7040 flag gone if the February file came back, otherwise unchanged). Results go on OPEN-1365 and OPEN-1076.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
