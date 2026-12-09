# UPDATE (NOT A GO): Indiana first scrape request, current facts at 2026-12-09 morning (OPEN-1085). Amends 0226d2f, 8223974, feb50ef, f70c37a

**What I need from you: nothing new to run.** NOT A GO. No go exists for the Indiana settings rollout or first scrape. Everything not listed stands.

| Line in the notes | Old | Now (evidence) |
|---|---|---|
| 0226d2f "Image" and gate A | v158 = revision 155 | **v160 = `ddp-scrapers:157`**, scrapers `527e52e2`, core `d09c2c4c` (PM session read, e6eba921/1487a762). #495 merge `38fb5f5f` is an ancestor of `527e52e2` (checked now). Prod cannot read ECS: the PM posts the revision in the go note |
| 0226d2f Order step 1 (people) | people load to do | **DONE**: 346 loaded (report in-IL 12-08, reply-verified), and the re-import at people `5290c688` done 04:30Z: 346 files, 0 created, 5 updated (report 6ba0c07c, Ramon's own go 516d9b98; reply-verified 99bb860b: gate J 0 of 6,550 unresolved). Gate 1 met |
| 0226d2f Order step 2 "blocked on Ramon-only values and a manifest PR that does not exist" | blocked | PR **#666 exists**, head **`d73b8449`** (draft, CLEAN); the four inputs were accepted 12-08; **five** lines (plus `scrape.load_on_fargate: true`, f70c37a); gate 2 on the host file must read all five |
| 8223974/feb50ef/f70c37a "dry run = 5 + riders (FL 4, IL 7)" | 16 lines | **STALE once #652 is merged first** (order #652 -> #679 -> #666): #652 (head `7b440c05`, open draft) flips `scrape.load_on_fargate` to true for 30 already-scraping or live states, so the whole-main pull from host `783cc6c0` shows **5 + 11 + 30 = 46 lines**. The go must name the 30 flips as a third rider or #652's rollout must be an earlier go of its own. #652 not merged at go time: 16 lines stands. Main now `ddc76eee` (#681, code only); manifest diff vs `783cc6c0` still exactly the 11 lines. #666 and #672 conflict in one test file (second merger keeps both) |
| Host manifest commit | `783cc6c0` | unchanged, no later settings-release report |
| Archive key (feb50ef Part 0g: `INDIANA_API_KEY` on the archive/db task and the collection task) | open | **still unanswered**: neither prod's 12-08 23:28 Part 0 batch (af743aad) nor the 12-09 04:30 reply answers it. Indiana is the only one of the three with `api_keys: [INDIANA_API_KEY]`. Please answer 0g in Part 0; a 401 or 403 on the first archive is a ticket, not a retry |
| Pins | ddp-sync at or after b15b758 | api-v3 `3022a0b5`, ddp-sync loader core `d09c2c4c`, exit 0 (ca4c5edd); broker `53cc97ed` live: no effect |

**Still exact (checked in 527e52e2):** trigger `POST /ddp-sync/v1/trigger/openstates-scrape/in?sessions=2026`, one run, no retry; the 2027 placeholder start is still **2027-01-04** (`SESSION_2027_START`), so run it **before 2027-01-04**; estimate 4.62 s a bill (v111 probe, unmeasured size); stop rules (2 h, 6 h, 10 h notes); no `timing.in` entry; LegBot off; windows to avoid; suggested weekday 13:00 to 16:00 UTC. Scheduled date per the PM's file: 12-19.

Tickets: OPEN-1085, OPEN-1087, OPEN-1141, OPEN-1461, OPEN-1250, OPEN-1441.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
