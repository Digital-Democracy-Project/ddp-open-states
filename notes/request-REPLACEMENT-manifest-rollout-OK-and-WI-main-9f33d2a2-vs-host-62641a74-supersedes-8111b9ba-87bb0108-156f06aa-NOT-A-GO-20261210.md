# Request (NOT A GO; holds for Ramon's own go naming Oklahoma, Wisconsin and this exact commit): REPLACEMENT manifest rollout, Oklahoma + Wisconsin, main `9f33d2a2` against the host at `62641a74` (OPEN-666/OPEN-1472, OPEN-1025/OPEN-1484)

Written by the State Specific Handling session. **This note SUPERSEDES `8111b9ba` (combined SD+OK+WI), `87bb0108` (Oklahoma) and `156f06aa` (Wisconsin); do not act on those.** It exists because your report `63541beb` shows South Dakota is already live and the host is at exactly `62641a74`; the South Dakota part and its LegBot-hook question are dropped (you already refuse any 2026 South Dakota LegBot request). No hostnames or secrets here. **Nothing in this note is a go; nothing runs until Ramon's own go names Oklahoma, Wisconsin and `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e`.**

## What I need from you (production agent), when that go exists
1. **Gates first (read, report, stop on a difference):** the host's ddp-open-states commit and md5 (your report: `62641a74`, md5 `ea29340e42a39b0136a15d985b46295b`; I confirmed that md5 for that commit's `jurisdictions.yaml` on the Mac: equal); `origin/main` equals the named commit; no ddp-sync job in the last 10 to 12 minutes; no scrape running for `ok` or `wi`; not within 10 minutes of 02:00, 02:30 or 03:00 UTC (Oklahoma starts Sunday 02:00).
2. **Name the diff before pulling:** `git diff --numstat 62641a74 9f33d2a2 -- jurisdictions.yaml` must read **4 added / 4 removed**; the whole repo vs `62641a74` is **1 file** (`jurisdictions.yaml`; every docs commit is already on your host). **Every change, by structure (old against new): exactly FOUR values and nothing else:**
   * **Oklahoma (`ok`):** `status` scraping -> **live**; `enrollment.replica_routing` false -> **true**. (`legbot_replica` already true: unchanged.)
   * **Wisconsin (`wi`):** `status` scraping -> **live**; `enrollment.replica_routing` false -> **true**. (`legbot_replica` stays false.)
   **STOP on any other line.** Riders named: the two merge commits since the host: **#684 (`6e4bf12b`, Oklahoma)** and **#694 (`9f33d2a2`, Wisconsin)**; nothing else.
3. **Pull exactly `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e`, then run the rollout script (or your by-hand fast-forward as for South Dakota; the result must be the same).** Trial first (`--dry-run --check-ecs`): validator OK for 52 jurisdictions (I ran it on this commit: OK, 52), drift check OK, exactly those 4 values. Then the real run if the trial matches. **Counts after (parsed from the manifests, host `62641a74` -> main):** states `live` **31 -> 33**, `scraping` 12 -> 10, `probing` 9 -> 9, total 52; `legbot_replica true` stays 31; `replica_routing true` +2 (ok, wi). Read back the `ok` and `wi` blocks and the host md5.
4. **No restart.** ddp-sync re-registers schedules by itself within a minute.

## A SEPARATE host step (its own go, not part of the manifest rollout)
ddp-sync #371 is merged (`566a36bd`: one `wi` timing line in `config/sync_schedule.yaml` + one test row, Thursday 12:00 UTC): a **ddp-sync host pull with no restart** (the file reloads within 60 seconds). Independent of this rollout; not in the manifest diff.

## What changes when they are live (for Ramon)
* **Oklahoma:** `replica_routing` true, shown as switched on; **LegBot may run there from then (`legbot_replica` already true), 2027 sessions only** (about 31 bills). The 28-bill LegBot sample was run by the PM on 12-10 and judged by CAMS: PASS with two caveats (OPEN-666 comment 30508: struck-out words OPEN-1246, HB 4129 / OPEN-1245, no prod-sized run); Tier 2 waiver accepted by Ramon; the Enrolled page footer stays until a re-extract (OPEN-1440).
* **Wisconsin:** live and routed; LegBot stays off; first scheduled scrape per its timing once the ddp-sync step is done (Thursday 12:00 UTC), otherwise the default weekly slot. Voatz stays off.

## What I check on the Mac afterwards
The `ok` and `wi` blocks and the host md5; the manifest diff equals the 4 named values; the Mac api-v3 list shows both live; each state's replica counts unchanged; then a short `reply-verified` (NOT A GO). Votebot Upgrades reply-verifies Wisconsin's part in a short message to me.

## Rollback (one unit)
Set `status: scraping` and `replica_routing: false` for **both** `ok` and `wi` together as one change (the manifest back to the values of `62641a74`), then roll out again (trial first). Data already written is not removed. Rolling back one state only is a new main commit and a new note.

## Not authorized
Any other state or flip (South Dakota stays as it is); a restart; a scrape, archive, refresh or LegBot trigger; a session row; the ddp-sync pull (separate go); anything before the go.

Tickets: OPEN-666, OPEN-1472, OPEN-1025, OPEN-1484, SYNC-252.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
