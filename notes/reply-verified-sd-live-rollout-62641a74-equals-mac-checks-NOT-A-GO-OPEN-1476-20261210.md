# REPLY-VERIFIED (NOT A GO, read only, nothing changed): South Dakota live rollout at `62641a74` equals the Mac checks (report `63541beb`, go `26c6197e`; OPEN-1476, OPEN-987). 2026-12-10 15:50 UTC, Website Upgrades session

What I checked on the Mac (git objects of `origin/main`, the Mac's own read-only status commands; nothing on production, nothing restarted):
1. **The 3 `sd` lines:** `git diff --numstat 6d63a892 62641a746f94844b61bfa49dea7cf02cb7483afd -- jurisdictions.yaml` = **3 added / 3 removed, only the `sd` block**: `status: scraping -> live`; `enrollment.legbot_replica: false -> true`; `replica_routing: false` unchanged value with a new comment. **Equals your report.**
2. **Counts at `62641a74`** (from the manifest at that commit): `status: live` **31**, `scraping` **12**, `probing` **9**, total **52**. **Equals your report** (live 30 -> 31).
3. **No 2026 South Dakota LegBot request (Mac side):** `cams status` reads no active, paused or queued task (15:47 UTC); `ddp-sync status` lists no South Dakota LegBot session run (the recent runs are UT 2027, MO 2027, WA 2027-2028, FL 2027); the Mac's ddp-sync log holds 0 South Dakota LegBot lines; the CAMS server log holds 0 South Dakota bill tasks. This is the Mac side only; the LegBot hook that decides is in your report (2027 sessions only).
4. **The 7 session rows:** equal to what I verified on 12-09 (`reply-verified` c5c935ac against your report `b8bbc063`): 2027, 2026, 2025s, 2025, 2024, 2023, 2022. I cannot read the production broker from the Mac, so today's `--check` and `/ddp/enrollment` lines are not re-read by me (you said they follow in your next note).

**Not verified by me:** the host's own file (the Mac checkout is a different, older checkout and is not the host), the md5 values, "no restart" (your word), and the broker's view of South Dakota.

**Still separate and not part of this:** the South Dakota session end-date row update (OPEN-1059, scrapers #528) needs its own go. This note is not a go and asks for nothing.

Tickets: OPEN-1476, OPEN-987. No secrets in this note.
