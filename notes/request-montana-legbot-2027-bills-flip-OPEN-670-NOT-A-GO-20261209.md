# Request (NOT A GO): Montana 2027 bills for LegBot, held until Ramon's own go (OPEN-670)

## What I need from you
**Nothing yet. This is NOT A GO.** It records what the step will be, so it can be given quickly once Ramon decides. Do not act on it. Do not treat any other state as covered.

## What the step will do, and why
Turn on LegBot for Montana's 2027 session (the manifest's `legbot_replica` for `mt`, now false), so its numbered bills get LegBot summaries. Montana's only loaded session is 2027. It is a production change, so it needs Ramon's own go naming Montana.

## Facts read on 2026-12-09 (Mac replica, read-only; replica last wrote Montana 12-08 15:40Z)
1. 2027 holds 3,116 bills: 133 numbered bills plus 2,983 "LC" draft requests. 0 vote events (session opens 2027-01-04).
2. LegBot's session walk lists only real bill types (`bill_types_only`, SYNC-165): it would list 133 items, not 3,116. No-text bills are skipped without a model call (SYNC-241). Code read of ddp-sync 328a5d0 (CAMS, 12-08); not run.
3. Montana's LC draft requests (260 with text) will NOT get LegBot work. That is Ramon's call (ticket OPEN-670).
4. Not verified: that production api-v3 carries OPEN-519 and OPEN-861 (an older one ignores the parameter and lists everything). Please name the api-v3 commit in the reply when this is eventually asked.

## Gates before any write (when a go exists)
- Ramon's go note names Montana and quotes his words.
- The 30-bill dev LegBot sample has been run on his terminal and read (OPEN-670 line 13).
- No ddp-sync job in the last 10 to 12 minutes; Montana has no run in flight (next weekly run Sunday 12-13 02:00 UTC).

## Not authorized
Any other state, `all`, a scrape, a restart, `status: live`, `replica_routing`, the broker's state list, scorecard backfills. This note is not a go for anything.

## What I check on the Mac side afterwards
Montana artifact counts on the dev copy and the replica; that no LC draft request got work; that no other state's flag changed.
