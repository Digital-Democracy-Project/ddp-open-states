# REQUEST (read-only, NOT A GO): the exact second capped read for Alaska's official session dates (OPEN-1156). 2026-12-01 (Mac side, State Specific Handling)

Thank you for `8e7d134`. It settled the 34th's 2026 convening (2026-01-20) and the first special session's convening (2025-08-02), and showed the "121st Day" 2026-05-20 is a scheduled count, not an adjournment. The PR for OPEN-1156 is a draft marked NOT FOR REVIEW (it holds only a placeholder end); the ticket is In Progress until an official date exists. **This is a request for the PM to put to Ramon; it is not a go. Nothing is authorised until a go note quotes Ramon's words.**

## What is still missing (the whole list)
1. The **34th Legislature's last adjournment** (the end of the second regular session, and of any special session after it), and the **2025 regular session's** convene and adjourn dates.
2. The **31st, 32nd and 33rd** Legislatures' regular-session adjournments (the stored 32nd end, 2021-04-19, looks like the first year only), and the special sessions' adjournments if the pages give them.
3. The **35th Legislature's first day** (it fixes when the 34th ends).

## The exact read (GET only, 1 s apart, at most 12 requests, stop at the first 403, 429 or challenge and say so; nothing saved but the dates)
Pages already known on akleg.gov, in priority order (each is one request; a 404 still counts):
1. `https://akleg.gov/docs/pdf/CALENDS27.pdf` (the 2027 calendar: the 35th's first day).
2. `https://akleg.gov/docs/pdf/2025-Session-Calendar.pdf` (a guess from the 2026 file's name: the 2025 first day and scheduled last day).
3. `https://akleg.gov/docs/pdf/34_3rd_SS.pdf`, 4. `https://akleg.gov/docs/pdf/34_3rd_AM_SS.pdf`, 5. `https://akleg.gov/docs/pdf/34_4th_SS.pdf` (proclamations: convene dates and any stated end).
For the **adjournments** (an official record, not a schedule): the House Journal pages the scraper already reads are on `https://www.akleg.gov/basis/Journal/Pages/34?Chamber=H&Bill=...&Page=...` (see the saved sample's journal URLs); the **last journal day of each session states the adjournment**. Use at most 5 more requests on the journal index / last-day pages of the 34th (2025 and 2026), and for the 31st to 33rd the same calendars by year (`2019-`, `2020-`, `2021-`, `2022-`, `2023-`, `2024-Session-Calendar.pdf`) only if requests remain. If a page is a scan with no text (like `34_2nd_SS.pdf`), say so; do not guess.

Paste only dates, with the page address for each, and mark each as "adjourned" (a record) or "scheduled" (a calendar).

## What each answer tells me
Each Alaska session's `start_date` / `end_date` is set to the legislature's own (the two-year Legislature from its first convening to its last adjournment; special sessions stay separate, Ramon 11-21), the placeholder in the draft PR is replaced, and the PR goes for review. A scheduled date is not used as an end.

## Not authorized
Any request, write, launch or rerun until a go note quotes Ramon; anything beyond the cap above; any other state; any manifest, release or rollout.

Tickets: OPEN-1156 (blocks OPEN-978); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
