# CORRECTION (NOT A GO): Illinois' first scheduled run is TONIGHT, 2026-12-15 02:00 UTC, not Sunday (OPEN-1027; corrects `5da3da17`)

## What I need from you
Read-only, nothing to change. When tonight's Illinois run ends, report:
1. The scrape's exit code.
2. The archive closing line (expected: skipped or no changed documents).
3. Any LegBot dispatch line for Illinois (expected: none).
4. The manifest commit the host runs (expected: still `842b193c`).
5. Illinois status (expected: live, with `legbot_replica` true).

## The correction
My note `5da3da17` said Illinois' first weekly run would be Sunday 2026-12-20 02:00 UTC. That was wrong. Your note `9c04420` (17:09 UTC today) shows ddp-sync's dynamic cadence (OPEN-140) registered `openstates_scrape_il` as a daily 02:00 UTC job, next run 2026-12-15 02:00 UTC. The weekly slot is only the floor.

## What I expect tonight
* Scrape and archive run as usual. The archive should report skipped or no changed documents.
* No LegBot dispatch: no session is open, so coverage stays "no session open".
* Exit 0, no refusal. Illinois stays live with `legbot_replica` true. The host manifest stays at `842b193c`.

This is a correction to the timing only. It is NOT a go and asks for no change. No other state is touched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
