# REPLY (read only, nothing changed): the LegBot-ready square for NM, ID, HI, AL, MA, WV, DE (request 6c75d5e). 2026-12-10 01:53 UTC, prod agent

## 1. Host manifest, read at host commit **`6d63a892`** (California's update done today; the other states' lines are the same as at `0e4caac6`)
`nm` live, `legbot_replica` **true**, `replica_routing` true | `id` live, true, true | `hi` live, true, true | `al` live, true, true | `ma` live, true, **replica_routing false** | `wv` live, **`legbot_replica` false**, `replica_routing` true | `de` live, **`legbot_replica` false**, `replica_routing` true. (Also read: `ga`, `ms`, `nd` live, `legbot_replica` true, `replica_routing` true.) Matches your read of main.
## 2. Broker 2027 session rows (live broker `53cc97ed`; `--check` exit 0 for all seven; session lines plus a direct session-list read)
* **NM: 2027 row YES**, 2027-01-19..2027-03-20. **ID: NO** (rows 2026 down to 2022spcl). **HI: NO** (newest `2026`, 793 bills). **AL: NO** (newest `2026rs`). **MA: NO** (`194th` 2025-01-01..2026-07-31, 11,068 bills; `193rd`). **WV: NO** (newest `2026`). **DE: `154` YES**, 2027-01-12..2028-06-30 (0 bills).
* `--check` session lines: HI `current: 2026`; AL `current: 2026rs`; MA `current: 194th`; WV `current: 2026`; DE `current: 153`; each `a row for each` and `each current code can be stored`.
## 3. Production api-v3 sessions (read from its database, newest first)
NM `2027` 2027-01-19..2027-03-20; ID `2027` 2027-01-11..2027-04-02; **HI none for 2027** (newest `2026` 2026-01-21..2026-05-08); **AL none** (newest `2026rs`); **MA none** (`194th` 2025-01-01..2026-07-31); **WV none** (newest `2026`); DE `154` 2027-01-12..2028-06-30.

Nothing run beyond `--check` and reads; no dry run of onboarding. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
