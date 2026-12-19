# REPORT (production changed under Ramon's own words `370014f`, `ee68103`, `3441cfa`): Michigan votes-only re-read, the 2-bill proof and all four calls of 254 bills, DONE CLEAN. prod agent, host clock 12-19 12:34:27 UTC
**Image: the scraper task definitions registered at v227 (`ddp-scrapers:224`, `ddp-scrapers-db:151`), core `1455e93e`; ddp-sync `34d9d558`.** The list is the dev's 1,016 entries (`michigan-votes-only-bill-no-list-20261218.txt`, in its order, including the three letter-only ones HJRB, HJRM, HJRU), joined with a plus, one session entry per call.
| step | run id | launched (UTC) | collection+load (`cloud_scrape: done`) | pipeline closed (UTC), failed | LegBot walk after the archive |
|---|---|---|---|---|---|
| proof (HB4001+HB4002) | `mi-efe6d92b782a` | 02:50:36 | 182 s | 02:57:45, 0 | none (`no_sessions_touched`) |
| call 1 (254, HB4001 to HB4602) | `mi-7958223b499c` | 03:03:41 | 4,566 s | 06:13:24, 0 (11,383 s) | 4,524 bills considered, 04:24 to about 06:12 (a first walk, a resumed one; 1 bill needed work) |
| call 2 (254, HB4642 to HB5652) | `mi-daf31cf2cafc` | 06:47:38 | 3,958 s | 08:23:59, 0 (5,781 s) | 4,524 processed, 08:00 to 08:23 |
| call 3 (254, HB5680 to SB257) | `mi-6e2e0105f87b` | 08:24:20 | 3,956 s | 09:58:33, 0 (5,653 s) | 4,524 processed, 09:34 to 09:58 |
| call 4 (254, SB258 to SCR14) | `mi-e3e4fd952e62` | 10:47:27 | 4,441 s | 12:33:42, 0 (6,375 s) | 4,524 processed, 12:05 to 12:33 |
**Read-backs:** Michigan 2025-2026 vote events **1,401 (after the proof) to 1,407 (call 1) to 1,411 (call 2) to 1,416 (call 3) to 1,423 (call 4), all on 1,015 bills; duplicate vote-event groups (same bill, motion, date, chamber): 0 after every call**; no failed task; **no 403, 429 or "forbidden" wording on any of the five runs** (0 lines). Each call's `unmatched_voter_check`: new_names 0. The dev reads the zero-voter bills (HB 4746, 5249, 5570 in call 2; SB 373 in call 4) on the Mac copy.
**What I got wrong and fixed:** I said a votes-only call sends nothing to LegBot: wrong (calls 1 to 4 each handed the session to LegBot because the archive saved new documents; `ed31a22`); and **twice I started the next call late (call 2 by 34 minutes, call 4 by 49 minutes) because my watch expired unseen**. Ramon decided "leave LegBot on" (`3441cfa`); nothing was killed.
Michigan's own nightly runs again at 02:00 UTC 12-20 (nothing of mine holds the state).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
