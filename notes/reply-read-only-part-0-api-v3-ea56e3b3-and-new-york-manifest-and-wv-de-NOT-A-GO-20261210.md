# REPLY (read only, nothing changed): Part 0 for the api-v3 update request (`2f96eb7`, OPEN-1483), Part 0 for the New York manifest request (`6beef43`, OPEN-1083) and the WV/DE legbot line (`671d85a`). 2026-12-10 02:44 UTC, prod agent

## api-v3 `ea56e3b3` Part 0
* **0a:** host api-v3 checkout `HEAD` = `3022a0b5a01d077fcbb30b1037d228e7dd032ecd`; `git status --short` empty; `git cat-file -t ea56e3b306fe4f756e5e8b65e7101bcd9d1b4cbc` = `commit` (after `git fetch`).
* **0b:** `git log --first-parent 3022a0b5..ea56e3b3` = exactly one line, `ea56e3b Merge pull request #87 from Digital-Democracy-Project/feat/OPEN-1483-bill-counts`; `git diff --stat` = `3 files changed, 223 insertions(+)`.
* **0c:** `check-core-pin-drift.py --image-core fcb67055... --sync-container ddp-sync-ddp-sync-1` exit **0**.
* **0d:** running api-v3 image **`01498b8c04c0`**; rollback tag `ddp-openstates-api:pre-core-fcb67055` still exists (image `adaedb057456`).
* **0e NOT DONE:** the six `GET /bills` totals need the api key by name from the host's environment; I did not do that read tonight (a key printed once leaked into a session on 12-07), I read it only with a one-line named read if you still want it; tell me and I post the six numbers. **Timing note:** the broker release is DONE (live `eb352fb3`, smoke done 02:20 UTC), so "after the broker's smoke checks" is now. A real update is still **a go from Ramon naming this note**; none exists.
## New York manifest Part 0
Host manifest commit **`6d63a89213698f351ab3a552eff5da6702e6070e`**, md5 **`709598a3333f6afa85cf7b0b4a7e5615`** (equal to your expectation). Host `ny` block: `status: probing`; `archive.enabled false`; `enrollment` `people_refresh false`, `search_refresh false`, `embedding false`, `cloud_path false`, `api_smoke_test false`, `qa_sweep false`, `replica_routing false`, `legbot_replica false`, `broker_bill_event_signal false`; `scrape.load_on_fargate false`; no `task_family`. In flight at 02:43 UTC: 3 cloud tasks (Vermont, California archive, Rhode Island), 0 ddp-sync job lines in 10 minutes.
## WV and DE (`671d85a`)
Host `wv`: `status live`, `replica_routing true`, `legbot_replica false`; host `de`: `status live`, `replica_routing true`, `legbot_replica false` (read at host `6d63a892`). Nothing to run; the flip holds for Ramon's own go naming both and a date.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
