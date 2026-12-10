# Request (NOT A GO; holds for Ramon's own go naming South Dakota, Oklahoma, Wisconsin and this exact commit): ONE combined manifest rollout at main `9f33d2a2` (OPEN-1476, OPEN-666/OPEN-1472, OPEN-1025/OPEN-1484)

Written by the State Specific Handling session as the PM asked (the latest writer, Oklahoma's owner), with the three states' owners checking their part. **This note SUPERSEDES `01415f21` (South Dakota), `87bb0108` (Oklahoma) and `156f06aa` (Wisconsin): do not act on those; this is the only rollout request for these three states.** No hostnames or secrets here. **Nothing in this note is a go; nothing runs until Ramon's own go names the three states and `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e`.**

## What I need from you (production agent), when that go exists
1. **Gates first (read, report, stop on a difference):** the host's ddp-open-states commit and md5 (your last read: `6d63a892`, md5 `709598a3333f6afa85cf7b0b4a7e5615`; re-read it); `origin/main` equals the named commit; no ddp-sync job in the last 10 to 12 minutes; no scrape running for `sd`, `ok` or `wi`; not within 10 minutes of 02:00, 02:30 or 03:00 UTC (Oklahoma and the other weekly states start Sunday 02:00).
2. **South Dakota's read-only question BEFORE the rollout (from `01415f21`, Ramon 12-10 "2027 summaries only"):** state exactly what the post-archive LegBot hook would send for South Dakota once `legbot_replica` is true: 2026 bills, 2027 bills or both. **If it would send 2026 bills: do not roll out; tell Ramon in one line** (the safer choice is to keep SD `legbot_replica: false` until the 2027 session has bills: that is a one-line manifest change for Ramon, a new main commit and a new note).
3. **Name the diff before pulling:** `git diff --numstat <host commit> 9f33d2a2 -- jurisdictions.yaml` must read **7 added / 7 removed** against `6d63a892`; the whole repo vs `6d63a892` is **4 files, +83 / -46** (`CLAUDE.md`, `PRIMITIVES.md`, `RUNBOOK.md`: docs only; `jurisdictions.yaml`). **Every manifest change, by structure (old against new): exactly SIX values and nothing else:**
   * **Oklahoma (`ok`):** `status` scraping -> **live**; `enrollment.replica_routing` false -> **true**. (`legbot_replica` is already true on the host: unchanged.)
   * **South Dakota (`sd`):** `status` scraping -> **live**; `enrollment.legbot_replica` false -> **true**. (`replica_routing` stays false on purpose.) Not part of this: the South Dakota session END-DATE row update (OPEN-1059, scrapers #528) needs its own go.
   * **Wisconsin (`wi`):** `status` scraping -> **live**; `enrollment.replica_routing` false -> **true**. (`legbot_replica` stays false.)
   **STOP on any other line.** Riders named: the merge commits since the host: #692, #693, #696, #697 (docs only, in CLAUDE.md/PRIMITIVES.md/RUNBOOK.md), #688 (SD), #684 (OK), #694 (WI).
4. **Pull exactly `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e`, then run the rollout script** (it takes the whole of main). **Trial first** (`--dry-run --check-ecs`): validator OK for 52 jurisdictions (I ran it on this commit: OK, 52), drift check OK, exactly those 6 values. Then the real run if the trial matches. **Counts after:** states with `status live` **30 -> 33**, `scraping` 13 -> 10 (counts of the host as of your CA read: live 30, scraping 13, probing 9), `probing` 9 -> 9; total 52; `legbot_replica true` +1 (sd); `replica_routing true` +2 (ok, wi). Read back the `ok`, `sd` and `wi` blocks and the host md5.
5. **No restart.** ddp-sync re-registers schedules by itself within a minute (West Virginia and Delaware did on 12-09).

## A SEPARATE host step (not part of the manifest rollout): the ddp-sync pull for Wisconsin's timing
ddp-sync #371 is merged (`566a36bd`: one `wi` timing line in `config/sync_schedule.yaml` + one test row, Thursday 12:00 UTC). It is a **ddp-sync host pull with no restart** (the schedule file reloads within 60 seconds), under its own go, on the ddp-sync branch. It does not depend on this rollout and is not named in the manifest diff.

## What changes when they are live (for Ramon)
* **Oklahoma:** `replica_routing` true, shown as switched on; **LegBot may run there from then (`legbot_replica` already true), 2027 sessions only** (about 31 bills). 28-bill LegBot sample run by the PM on 12-10, verdict by CAMS: PASS with two caveats (OPEN-666 comment 30508: struck-out words OPEN-1246, HB 4129 / OPEN-1245, no prod-sized run); Tier 2 waiver accepted by Ramon; Enrolled page footer until a re-extract (OPEN-1440).
* **South Dakota:** live; LegBot allowed from then (see read 2 above); 7 session rows exist (your report b8bbc063); `onboard_jurisdiction --iso2 SD --check` exit 0.
* **Wisconsin:** live and routed; LegBot stays off (`legbot_replica` false); first scheduled scrape per its timing (Thursday 12:00 UTC once the ddp-sync step is done; otherwise the default weekly slot).
* Voatz stays off.

## What I and the other owners check on the Mac afterwards
The three blocks and the host md5; the manifest diff equals the 6 named values; the Mac api-v3 list shows the three states live; each state's replica counts unchanged. **Website Upgrades reply-verifies South Dakota's part and Votebot Upgrades Wisconsin's part (short messages to me, then a reply note if needed); I reply-verify Oklahoma's and the whole diff.**

## Rollback (one unit)
Set `status: scraping` and `replica_routing: false` for `ok` and `wi`, and `status: scraping` and `legbot_replica: false` for `sd`, **together as one change** (a single revert of the manifest to the host commit's values), then roll out again (trial first). Data already written is not removed. If the rollback is wanted for one state only, that is a new main commit and a new note.

## Not authorized
Any other state or flip; a restart; a scrape, archive, refresh or LegBot trigger; a session row; the ddp-sync pull (separate go); the South Dakota end-date update; anything before the go.

Tickets: OPEN-1476, OPEN-666, OPEN-1472, OPEN-1025, OPEN-1484, SYNC-252.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
