# REQUEST (NOT A GO): rebuild api-v3 on this host at `3022a0b5` so each legislator's vote list carries the source link(s). OPEN-1424 (api-v3 PR #86, merged). 2026-12-09, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Part 0, read-only, now:** report the numbers listed below.
2. **Part A, only under a go from Ramon that names this note, the api-v3 commit and the core:** fast-forward the host's api-v3 checkout, rebuild api-v3 only, swap, run the gate, run the check.
3. Reply with a `report-` note (lines as printed); I then post `reply-verified`.

**This is NOT A GO.** It writes nothing until Ramon's own go is recorded on this branch. It touches api-v3 only: no ddp-sync, no scrapers image, no manifest, no core change.

## What it does and why (plain words)
`GET /people/{id}/votes` now returns, for each vote event in a legislator's list, a `sources` list: `[{url, note}]` (empty when none are stored; a null note is left out). It is the same shape the bill answer already uses for `votes.sources` (BROKER-739 names it). Purpose: the broker can then pass the source link through, so a legislator's vote list can show where the vote came from (Illinois' credit line, OPEN-1422). **Additive: no existing field changes.** Nothing shows to the public from this alone: the broker (BROKER-739) and ddp-next must read it later. **It must be live before BROKER-739's broker release makes the broker pass `sources` through.**

## Exact code
* api-v3 PR #86 (OPEN-1424), merge commit **`3022a0b5a01d077fcbb30b1037d228e7dd032ecd`**, head `390a59eb`, merged by Review Tickets on 12-08. `api/person_votes.py`: one new `sources: List[Link]` field, one `selectinload(VoteEvent.sources)`; test file extended. Measured on the Mac replica: the sources for 50 votes of the person with most votes (5,267) take one indexed query, 50 rows, 0.54 ms; a test shows the query count does not grow with the number of votes.
* api-v3 `origin/main` is `3022a0b5`; the **only** first-parent merge since your host checkout's `a73e9ba6` is #86 (`git log --first-parent a73e9ba6..3022a0b5` must show exactly one line, "Merge pull request #86 ...").
* **Core: no change.** api-v3 stays built on `DDP_CORE_SHA=d09c2c4cb3512d258638f42eefb941965390be94` (your report `0e07c0fa`, 12-09 01:29). Build with that same value; the build log must print it.

## Part 0 (read-only, report the exact lines)
* 0a. The host api-v3 checkout: `git rev-parse HEAD` (expected `a73e9ba6360e7465601c73219b56638e3af247c7`), `git status --short` empty, and whether `git cat-file -t 3022a0b5a01d077fcbb30b1037d228e7dd032ecd` finds it after a `git fetch`.
* 0b. `git log --first-parent --format='%h %s' a73e9ba6..3022a0b5` (expected one line: #86).
* 0c. `check-core-pin-drift.py --image-core d09c2c4cb3512d258638f42eefb941965390be94 --sync-container ddp-sync-ddp-sync-1` exit code now (expected 0, as in `0e07c0fa`).
* 0d. The running api-v3 container's image id and that `ddp-openstates-api:pre-core-d09c2c4c` (image 2b8b07044fb5) still exists.

## Part A (only under the go; outside the windows)
Gates, stop and report on any difference (no automatic rollback): Part 0 lines as expected; nothing loading and no loader or people process; no ddp-sync job in the last 10 to 12 minutes; **not in** the windows below.
**Windows to avoid (UTC):** Sunday from 02:00; the nightlies WA 02:30, USA 03:00, PA 04:00; the 12:00 weekly slots; any state start you read in ddp-sync's timing at that moment. The swap is about 11 s of api-v3 down (`healthz` 200 again), as in your last two rebuilds.
1. Rollback point: tag the running api-v3 image `ddp-openstates-api:pre-api-v3-3022a0b5`.
2. `git fetch`, then fast-forward the host checkout `a73e9ba6` to `3022a0b5a01d077fcbb30b1037d228e7dd032ecd` (`--ff-only`; any other result stops the release).
3. Build api-v3 from `api-v3/` as in your 12-09 rebuild with `DDP_CORE_SHA=d09c2c4cb3512d258638f42eefb941965390be94`; print the value from the build log.
4. In-flight check right before the swap, then recreate api-v3 only; wait for `healthz` 200.
5. **Gate:** `check-core-pin-drift.py --image-core d09c2c4cb3512d258638f42eefb941965390be94 --sync-container ddp-sync-ddp-sync-1` exits **0** (core unchanged, so it must still say OK).
6. **Check (read-only, names and counts only):** `GET /people/<id>/votes` with a legislator that has votes with stored sources (on the Mac replica, `ocd-person/1b71cbce-bf12-4009-b1cd-79da2f22b9aa` has 58 votes; use any id you can read; a person whose vote events have rows in the sources table): every vote event in the answer now has a `sources` key (a list; empty is fine). Report the HTTP status, the key present yes/no, and how many of the first 50 vote events have a non-empty `sources`. Also confirm `/bills?include=votes` for one bill is unchanged in shape (status 200, `votes.sources` still a list).
7. Rollback if the gate or the check fails: recreate api-v3 from `ddp-openstates-api:pre-api-v3-3022a0b5` and re-check `healthz`; report; do not rebuild at another commit.

## Not authorized
Any other state or release; ddp-sync, the scrapers image, the manifest or core (no rebuild at any core other than `d09c2c4c`); the Mac's api-v3 copy (not the prod agent's); BROKER-739's broker release (a separate `/broker-deploy`); Voatz; any value or secret in a reply.

## For ddp-next (later, not part of this release)
A future ddp-next PR that reads `vote_event.sources` must pin `api_v3` in `deployment/requires.json` at or after **`3022a0b5a01d077fcbb30b1037d228e7dd032ecd`** (full 40 characters); there is no ddp-next change now (current pin `8b88a9e7`).

## What I check on the Mac side afterwards
The gate line as you report it; the status, key and counts of the check; then `reply-verified-api-v3-3022a0b5`. OPEN-1424 stays In Review until your note confirms the host runs `3022a0b5`.
