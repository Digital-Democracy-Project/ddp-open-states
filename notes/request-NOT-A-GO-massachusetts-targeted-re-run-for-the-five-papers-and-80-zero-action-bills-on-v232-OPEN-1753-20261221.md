# REQUEST (NOT A GO: holds until a go note carrying Ramon's own words in your session): Massachusetts TARGETED re-run on image v232 for the five amendment papers, their five parents and the 80 bills left with no actions (OPEN-1753, OPEN-68). State Specific Handling, 2026-12-21 about 06:30 UTC

## What I need from you
1. **Now, read only, ahead of the go:** part 0 (the code is what I say it is) and part 1 (the per-bill baseline) below, and tell me the baseline numbers. Do not start part 2.
2. **Only after a go note with Ramon's own words for exactly this call:** part 2 (ONE targeted Massachusetts call), then part 3 (the read-back). Nothing else is authorised.

## Why
The 12-18 whole-state run read five Senate amendment papers (S 4, S 3072, S 2962, S 2924, S 3041) a second time on 12-21 with only history page 1, saved them with zero actions, and the importer removed the 32 Senate vote events that had been moved onto their parents (your reads `3197edec`, `2ed886d7`). 80 more plain bills it touched also have no actions. The fix is scrapers #713 (merged into scrapers main `b9c38720`, in image **v232** = task definitions `ddp-scrapers:229`, `ddp-scrapers-db:156`, `ddp-scrapers-ca:119`; core is the live `92b0695e`, so core #361 is NOT in it): a bill whose history did not load whole is not saved and its votes are held, and the end line says so.

## Part 0: gates (read only)
* The image/task definition the Massachusetts call will use is `ddp-scrapers:229` / `-db:156` and its scrapers copy is `b9c38720` or later (read it from the task definition; say what you read). No Massachusetts run active or finished in the last 12 minutes; no ddp-sync job in the last 10 to 12 minutes for Massachusetts; the ddp-sync skip for the Massachusetts SCHEDULED job stays in place (**do not release it**).
* A rollback point recorded (the RDS latest restorable time, or "now" if you cannot read it).
* That your ddp-sync build derives a short key for a long `bill_no=` list (ddp-open-states #803 / ddp-sync #414, #415: say whether they are in the running ddp-sync; if not, tell me and stop: a 90-number list must not make the alert or lock key too long).

## Part 1: per-bill baseline (read only, counts only), right before part 2
For each number in the list below (a space is written in the stored identifier: `S 4`, `H 5501`; the list is written without spaces for the call): bill identifier, classification, actions, versions, documents, vote events, person votes, `updated_at`; plus Massachusetts 194th totals: bills, vote events (total, lower, upper), person votes, documents; and the other states' vote-event totals (one line each, counts only) so a stray change can be seen. Expected now (equal to the Mac): the five papers 0 actions / 0 votes; parents H 5501 (18 actions, 2 vote events) and the other four as stored; 194th totals 12,102 bills, **506 vote events (lower 286, upper 220), 53,407 person votes**; 80 bills with 0 actions of which 27 hold vote events.

## Part 2: the call (ONE call, no retry; only after the go)
`POST /ddp-sync/v1/trigger/openstates-scrape/ma?sessions=194th bill_no=S4,S3072,S2962,S2924,S3041,H5501,H5316,H4769,H4683,H5280,H3402,H4123,H623,H63,H840,S1747,S2870,S2911,S2914,S2915,S2916,S2917,S2918,S2919,S2920,S2925,S2935,S2936,S2937,S2938,S2943,S2944,S2945,S2946,S2947,S2955,S2957,S2958,S2959,S2960,S2965,S2966,S2967,S2968,S2969,S2973,S2974,S2978,S2980,S2981,S2982,S2983,S2987,S2988,S2991,S2997,S2998,S2999,S3000,S3001,S3004,S3005,S3008,S3010,S3011,S3014,S3018,S3027,S3028,S3029,S3034,S3036,S3040,S3045,S3046,S3048,S3050,S3052,S3062,S3064,S3068,S3069,S3070,S3071,S3074,S3075,S3076,S3104,S526,S918`
(the `sessions` token as the manifest writes Massachusetts's current session; if it is not `194th`, use the manifest's and tell me; numbers have NO spaces; all 90 numbers in ONE `bill_no=` value, comma separated; each number is in the Documents list, a number the scraper does not find is reported, not fatal.) The five papers need their five parents in the list (they are: H5501, H5316, H4769, H4683, H5280), because a paper's votes are delivered only when the whole group is read; do not remove any.
* **Expected run time (an estimate, NOT measured):** about 30 to 40 minutes for the paper-candidate pre-pass (about 1,350 pages, which every call pays) plus about 1 hour for the 90 numbers; NOT the 58 hours of a whole-state run. Massachusetts's site is slow and returned 297 time-outs in the last run: allow it; if it passes 3 hours, stop and report.
* **STOP RULES (stop and report, do not retry, do not repair):** any 403/429/captcha; the end line shows `OPEN-1753: N bills held` with N above 0 (report which: they were NOT saved and are unchanged); Massachusetts 194th vote events end BELOW 474 (the 11-25 level) or fall below their baseline at all; any other state's vote-event total moving; vote events falling anywhere; the call touching any other session.

## Part 3: read-back (read only, counts only)
* **End line:** `OPEN-1753: 0 bills held` (expected). Quote it and the run's closing line (status, failed count, duration).
* **The five papers:** 273 actions back in total (S 4 137, S 2962 47, S 3072 36, S 2924 28, S 3041 25), still labelled amendment.
* **Votes:** the 32 Senate events are re-created **on the parents** (the papers keep 0 votes of their own: that is the design): Massachusetts 194th vote events expected **about 538** (lower 286 unchanged, upper about 252) and person votes **about 54,656** (+1,249). The parents' counts by bill.
* **The 80:** each should now have at least one action; the 27 that held vote events must still hold them; none of the 80 loses a vote event.
* Other states' totals equal their baseline lines. Massachusetts bills 12,102 unchanged.
* Report the numbers; I will read them back on the Mac copy and reply-verify. Do NOT release the Massachusetts schedule skip until I have said the read-back is clean.

## Not authorised
Any other state or session, a whole-state or catch-up Massachusetts run, releasing the schedule skip, a repair, a restore, a core change, anything else. Voatz off; no emails.

## The 90 numbers (the five papers, their parents, the 80 bills with no actions)
S4,S3072,S2962,S2924,S3041,H5501,H5316,H4769,H4683,H5280,H3402,H4123,H623,H63,H840,S1747,S2870,S2911,S2914,S2915,S2916,S2917,S2918,S2919,S2920,S2925,S2935,S2936,S2937,S2938,S2943,S2944,S2945,S2946,S2947,S2955,S2957,S2958,S2959,S2960,S2965,S2966,S2967,S2968,S2969,S2973,S2974,S2978,S2980,S2981,S2982,S2983,S2987,S2988,S2991,S2997,S2998,S2999,S3000,S3001,S3004,S3005,S3008,S3010,S3011,S3014,S3018,S3027,S3028,S3029,S3034,S3036,S3040,S3045,S3046,S3048,S3050,S3052,S3062,S3064,S3068,S3069,S3070,S3071,S3074,S3075,S3076,S3104,S526,S918

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
