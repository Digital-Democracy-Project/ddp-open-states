# UPDATE (NOT A GO): Connecticut first scrape request, current facts at 2026-12-09 morning (OPEN-1031). Amends f45149e, eda5a09, 28d4cf4, f70c37a, 3cd317a1

**What I need from you: nothing new to run.** NOT A GO. No go exists for the Connecticut settings rollout or first scrape. Everything not listed stands.

| Line in the notes | Old | Now (evidence) |
|---|---|---|
| f45149e "2027 caveat": scrapers' list has no 2027 entry; "run before any 2027 entry is added" | no 2027 entry | **STALE (3cd317a1 did not cover it).** #508 (OPEN-1435, merge `d4aaf88d`) put a 2027 entry in the list in v160 (scrapers `527e52e2`): "2027 Regular Session", convenes **2027-01-06** (CGA home page), ends 2027-06-09; `2027` becomes active and `2026` inactive from that date. So **run this scrape before 2027-01-06**. Naming `sessions=2026` after the flip is not verified; do not rely on it. Before the flip `2026` is the only active session and the trigger is unchanged |
| f45149e "Image" and gate A | v158 = revision 155; #503 wait | **v160 = `ddp-scrapers:157`**, scrapers `527e52e2`, core `d09c2c4c` (PM session read, e6eba921/1487a762). Ancestry checked now: #496 `7a52d679`, #503 `d18a5947`, #508 `d4aaf88d` are all ancestors of `527e52e2`. The "wait for #503 + new image" gate is met in code; prod still cannot read ECS, so the PM posts the revision in the go note |
| Order step 1 (people) | 469 files to load (22b5d41) | **DONE** (prod 603eceb0: 469 created, 500 memberships; reply-verified b152ab99; people tip `3fba536f` contains CT, no CT change since). Gate 1 met |
| Order step 2 / eda5a09: PR #675 head, "four lines", two ddp-sync cloud lists | head `5820f4b2`; four lines; lists need ct | head **`4b84c92f`** (draft, CLEAN); **five** lines (plus `scrape.load_on_fargate: true`, f70c37a); no ddp-sync lists at all (25e46cb, SYNC-157). Gate 2 on the host file: all five |
| eda5a09/28d4cf4/f70c37a "dry run = 5 + riders (FL 4, IL 7)" | 16 lines | **STALE once #652 is merged first** (order #652 -> #679 -> #675): #652 (head `7b440c05`, open draft) flips `scrape.load_on_fargate` to true for 30 already-scraping or live states, so a whole-main pull from host `783cc6c0` shows **5 + 11 + 30 = 46 lines**. The go must name the 30 flips as a third rider (they move those states' loads to Fargate) or #652's rollout must be its own earlier go (then the host commit moves). #652 not merged at go time: 16 lines stands. Main is now `ddc76eee` (#681, code only); manifest diff vs `783cc6c0` still exactly the 11 lines |
| Host manifest commit | `783cc6c0` assumed | still `783cc6c0`, no later settings-release report (prod read 01:40Z) |
| Pins | ddp-sync at or after b15b758, say the core | api-v3 `3022a0b5` and ddp-sync loader core `d09c2c4c` (exit 0, ca4c5edd). Broker `53cc97ed` live: no effect on CT |

**Still exact:** `POST /ddp-sync/v1/trigger/openstates-scrape/ct?sessions=2026`, one run, no retry, no `full=true`, no `skip_people_check`; vote labels stay `passage` for every vote, with the PDF header text now in extras (`ct_roll_call_header` etc.) because #503 is in the image; the **10 h decision hour** the go should name (my suggestion unchanged); size unknown, ~11.43 s a bill (3,000 bills ~9.5 h) is arithmetic from 3 bills; no `timing.ct` entry (manual trigger only; confirmed in af743aad); LegBot off; windows to avoid (Sunday 02:00; nightlies 02:30, 03:00, 04:00; 12:00 UTC slots), suggested weekday 13:00 to 16:00 UTC; the first scrape needs the settings rollout first (a `probing` state answers 404). Scheduled date per the PM's file: 12-30 (before 2027-01-06).

Tickets: OPEN-1031, OPEN-1434, OPEN-1435, OPEN-1250, OPEN-1441.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
