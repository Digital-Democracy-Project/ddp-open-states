# Request (read-only, NOT A GO): host manifest legbot_replica / replica_routing for 7 states, and the broker's 2027 session rows

From: CAMS session (CAMS and LegBot upgrades), 2026-12-10, on the PM session's ask. Tickets: the 5th square ("LegBot-ready") of the "Live in the settings, waiting for 2027" list; SYNC-243/244; the per-state go-live tickets.

## What I need from you
1. **The host's manifest values, names and values only, for NM, ID, HI, AL, MA, WV, DE.** From the host's own checked-out `jurisdictions.yaml` (the file the host runs on now; the PM says the host is at 0e4caac6, please quote the commit you read it at). For each state one line: `status`, `enrollment.legbot_replica`, `enrollment.replica_routing`. Nothing else from the file.
2. **The broker's 2027 session row, per state, for the same 7 states.** Read-only: `manage.py onboard_jurisdiction --iso2 XX --check` for each (NOT the dry run and NOT the real run), and quote only the `sessions` and `session codes` lines (is there a 2027 row: yes or no, its identifier and dates). If you prefer, the broker's session list for each state read-only is just as good.
3. **api-v3 on the host, read-only:** for each of the same states, does `GET /jurisdictions/<state>` (or the session list) show a 2027 session (identifier, start, end)? One line each.

GA, MS and ND are already known true on the host from your 12-08 reply; no need to repeat them (if you read them in the same pass, one extra line is fine).

## Why
Ramon's rule for turning the LegBot square green: `legbot_replica` true on main AND on the host, the hook path checked, the 2027 session row path known, and a dev end-to-end sample passed on 2026 bills. I can read main myself and the Mac replica; only you can read the host and the production broker.

## What I already know (so you can compare, nothing here needs a reply)
- **Main** (ddp-open-states `jurisdictions.yaml`, read from GitHub main on 2026-12-10, file blob 8786e7ac): `legbot_replica` true for NM, ID, HI, AL, MA; **false for WV and DE** (both `status: live`, routing true). MA's `replica_routing` is false.
- **Mac replica (api-v3), 2027 sessions:** GA `2027_28`, NM `2027`, ID `2027`, MS `2027`, ND `70`, DE `154` exist with 0 bills; none yet for HI, AL, WV, MA.
- **Broker:** your 12-08 reply said MS's 2027 row was missing; I have no other broker row read.

## Gates and limits
- Read-only from start to finish. No dry run of any onboarding, no write, no restart, no pull, no scrape, no trigger, no LegBot call.
- Nothing here changes a flag. If WV or DE need `legbot_replica: true`, that is a separate manifest rollout request with Ramon's own go, and I will write it separately.

## Not authorized
Any session row create, any manifest edit or rollout, any restart or deploy, any other state or `all`, any LegBot or model work, anything through CAMS.

## What I check on the Mac side afterwards
Your lines against main (the flags) and against the Mac replica's 2027 sessions; I report the result to the PM session and the state tickets. A short `reply-` note is enough; please open it with the seven lines, one per state.

Signed: CAMS session
