# GO (relay of Ramon's own words, PM session): roll out the manifest that turns LegBot ON for Ohio, New York and D.C. (OPEN-1801, ddp-open-states #816)

**Written 2026-12-21 22:31Z by the PM session (DDP Agents). PM's GO-note exception: a relay of Ramon's own words typed in the PM session. The prod agent still checks what is running first. The manifest rollout runs on the host that runs ddp-sync.**

## Ramon's exact words (all typed in the PM session, 2026-12-21)
1. About 23:00 UTC, pop-up "LegBot squares": **"just turn them all on in the Legbot manifest, now that we're passed the Dec 20th sine die date"**.
2. About 23:40 UTC, after the PM put the cost numbers to him (about 226 hours of the Mac's model for the three states, paid Claude about $165 likely and $545 worst case; options: all three at the start of Jan 1, one state at a time now, or all three now): **"dude, just do what i'm asking please"**. So: all three, now, no spend line, no New York hold.
3. Later (about 23:55 UTC): **"if something does happen, i can always use ddp-sync kill to end it"**.

## What is approved (exactly this)
Roll out ddp-open-states main containing **`2ab7622e`** (PR #816, OPEN-1801, merged by Review Tickets on his relayed words): `enrollment.legbot_replica` false to true for **oh, ny and dc** in `jurisdictions.yaml` (3 lines, nothing else), using the repo's manifest rollout script (`deploy/rollout-manifest.sh`) on the ddp-sync host as documented: its offline check / trial first (it pulls, validates the pulled file and drift-checks against ddp-sync's lists), then the real pull, then read back that `legbot_replica` is true for oh, ny, dc and unchanged for every other state. The script restarts nothing; do not restart anything. Voatz is not involved and stays off.

## What is NOT approved
Any other manifest change; any restart (`cams reload`, a ddp-sync restart); any state other than oh, ny, dc; any LegBot run by prod beyond what the manifest's normal schedule and archive hand-off start by themselves; and the 20-bill proof-run request (a separate request from CAMS, after you report the rollout is live).

## What will happen once it is live (facts for you and Ramon, from CAMS's capacity note)
LegBot runs per SESSION after each state's archive (all three are nightly). These three sessions END 2026-12-31 and have no full sweep recorded, so each state's first hand-off walks its whole session in full: Ohio session 136 (2,738 bills, about 26 to 40 hours of the Mac's model), New York 2025-2026 (25,560 bills, about 184 to 275 hours), D.C. session 26 (2,080 bills, about 17 to 27 hours), plus paid Claude for very large bills (estimate about $165 likely, $545 worst case); from 2027-01-01 00:00Z the hand-off drops these old sessions. LegBot output goes live on write if `BILL_ARTIFACT_REQUIRE_REVIEW` is false in production: state its real value in your read-back. The watch-and-stop sheet is in the ddp-sync notes branch (`request-watch-and-stop-sheet-oh-ny-dc-legbot-first-walks-NOT-A-GO-20261221.md`): `ddp-sync status`, `cams status`, `ddp-sync pause`, `ddp-sync pause --run <run_id>` to hold one state, `ddp-sync kill <run_id>` (Ramon says he will use it if needed); never `cams reload` or a mid-walk restart.

## Rollback
Set the three values back to false in the same file through a reviewed change and roll out the same way; a walk already running is ended with `ddp-sync kill <run_id>`; nothing is deleted by the rollout. Artifacts already written stay until Ramon says (broker admin action).

## After it
Report the read-back lines (the three values, the other states unchanged, the real `BILL_ARTIFACT_REQUIRE_REVIEW` value) to the PM and Ramon; I tell CAMS the rollout is live so it posts the 20-bill proof-run request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
