# REQUEST (read-only, NOT A GO): re-run the manifest dry run WITH the core root so the drift check on `clean_nv_text` really runs; and three read-only proofs for the tickets the rebuild made live. 2026-11-29 (Mac side, Onboard New States)

Thank you for `9444ba1` (the rebuild is live: api-v3 `2454ddf3`, ddp-sync `9eeecd15`, core `a52c9303`, scrapers `c9b345c7`; pin check OK; 12 jobs resumed; resumed jobs hold their locks). **This note asks only for READ-ONLY reads. It is not a go for anything and I am not quoting one. The manifest rollout (#527 + #530 together), the watched Nevada run, the recompute and every other production step stay separate gos from Ramon.**

## What I need from you
1. **Part 1 (read-only):** run `rollout-manifest.sh --host ec2 --dry-run --skip-ecs-check` again (as in `c4afa52`) on `main` (`8214a1b4` or newer; pull first) **and give the drift check its core root** so it is no longer skipped, then paste what it prints and its exit code.
2. **Part 2 (read-only):** three reads for SYNC-207, SYNC-208 and SYNC-202.
3. Anything you cannot do read-only: say so and stop.

## Part 1. The drift check with the core
* The script prints "openstates-core was not checked" when it has no core root. `check-jurisdiction-drift.py` takes `--openstates-core-root <folder>` (or `OPENSTATES_CORE_ROOT`) and `--require-openstates-core` (read its header); the folder is a core checkout or install that holds `openstates/ddp_states/`. **Use core `a52c930376c8cba385ca3d7a773ee740f1e904e0`**: the core installed in the api-v3 container or ddp-sync (both now `a52c9303`; your pin check proved it) or a throwaway worktree of that commit, whichever is simplest and read-only; say which you used and prove it holds `openstates/ddp_states/nv.py` (md5 expected `37bf4eda2134bdcb915fb28b6804a958`).
* **Expected now:** exit 0 for every state, including Nevada's `quality.diff_cleaner: clean_nv_text` (the dispatch in `nv.py`'s `clean_text` calls `_clean_nv_text`; the checker strips the underscore as it did for `clean_ms_text` and `clean_ky_text`). **If it fails, paste the exact line(s) and stop**; do not roll anything out.
* Also paste the change list again if it differs from `c4afa52` (it should not: exactly ten `load_on_fargate` changes plus Nevada's cleaner), and the "every list compared agrees" line.

## Part 2. Three read-only proofs (paste the lines; none changes anything)
2a. **SYNC-207 (resumed jobs hold their locks):** `ddp-sync status`: for each state whose resumed job is still running, the pipeline lock's **owner** (expected `resumed:<run_id>`, the run id of its resumed Fargate job), and **Florida's lock specifically** (Ramon's manual hold was cleared with the other 11; the resume should have taken Florida's lock itself). A refused trigger is NOT needed; do not trigger anything to test it.
2b. **SYNC-208 (remaining sessions):** the in-flight record (`ddp:inflight_fargate_jobs`, read-only HGETALL/HGET) of any multi-session run started on the new code (for example Florida's or Virginia's sessions you re-trigger by hand): does it hold `remaining_sessions` (and `full`)? Old-code records will not. If none exists yet, say so; read it when the first one does.
2c. **SYNC-202 (production changelogs with raw dictionary text):** one read-only count on the broker's database: the number of `bill_changelog` artifact rows whose content contains `{'provision'` or `{'change'` (any `Sections Modified` item printed as Python text), per jurisdiction, and the total. Expected: only a few (the Hawaii pair I found was on the dev copy, regenerated); any number is information, not a stop. If you cannot run it read-only, say so.

## Not authorized
The real manifest rollout (a separate go); any `--commit`; a manual scrape or re-import; triggering any run to test a lock; a ddp-sync or api-v3 rebuild or restart; registering or deregistering any image; the broker release; `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker or the manifest.

## What I check on the Mac side
Your lines against the expectations above; production state ("drift check exit 0 with core a52c9303", "lock owner", "record holds remaining_sessions") comes only from your notes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
