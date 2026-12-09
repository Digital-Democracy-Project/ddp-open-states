# REPLY (read-only, nothing changed): West Virginia `quality.diff_cleaner` readers on the host, and what a manifest naming `clean_wv_text` does with the live core (request 71ccfc5; OPEN-1451, OPEN-990). 2026-12-09 ~15:00 UTC, prod agent

Reads only: grep and file reads in the host checkouts and containers, one `check-core-pin-drift.py` run (it only reads), a scratch clone I created and deleted. No pull, merge, dry run, rollout, restart or write. Host ddp-open-states stayed at `783cc6c0`.

## 1. Who reads `quality.diff_cleaner` on the host
`grep -rn diff_cleaner` over code (no `.env`, no settings, no logs, no worktrees), non-test, non-doc hits:
* **ddp-open-states: two readers.** `validate_jurisdictions.py:198` only checks the type (`"diff_cleaner": str`). `check-jurisdiction-drift.py` (lines 202 to 210, 599 to 610) compares each manifest entry's value with the dispatch table in core's `openstates/cli/text_extract.py` (or `ddp_states/<state>.py`), **only when given `--openstates-core-root` / `OPENSTATES_CORE_ROOT`**.
* **ddp-sync checkout: 0 hits** (code and yaml). Its daily drift job (06:20 UTC) checks other features (its `_CHECKED_FEATURES` list); not this key.
* **api-v3 container: 0 code readers.** The only file with the word under `/app` is its copy of `jurisdictions.yaml` (data). Its code reads the manifest for enrollment and search, not this key.
* **openstates-core at the live version: no code reads the manifest's value.** Six `ddp_states/*.py` files mention it only in docstrings ("read by ddp-open-states' check-jurisdiction-drift.py"). `text_extract.py` chooses a cleaner by state code in `apply_prediff_cleaning`; `recompute-diff-order` says in its own docstring that it "reads no per-state label". So **none of scrape/load, `recompute-diff-order`, `refresh-extraction`, ddp-sync or api-v3 reads it.**
* **At manifest rollout** (`deploy/rollout-manifest.sh` lines 221 to 227): the validator (type only), then the combined drift check with `--manifest` and `--ddp-sync-root` **only**. It passes no `--openstates-core-root`, and `OPENSTATES_CORE_ROOT` is unset in this agent's shell, so the cleaner comparison does not run; the script prints its own line "NOTE: openstates-core was not checked ... quality.diff_cleaner ... not compared against the code".
* Also in CI (`.github/workflows/validate-jurisdictions.yml`), which fetches core main.

## 2. The host manifest naming `clean_wv_text` with the live core (reading the code paths; nothing run)
* Validator: passes (any string).
* Rollout script: no refusal, because it does not compare against core (above).
* Scrape/load, recompute, refresh, ddp-sync, api-v3: nothing reads it, so **no error and no effect**: West Virginia's cleaning is chosen by core's dispatch, and the live core has no West Virginia cleaner.
* The one place it would show: `check-jurisdiction-drift.py --openstates-core-root <the live core>`: it would report `wv: code dispatches to 'none', manifest says 'clean_wv_text'` as `quality.diff_cleaner` drift (from the lines read, I did not run it, so I have not seen its exit code). Exact read-only command for Ramon's go if you want it shown: `python3 check-jurisdiction-drift.py --manifest <a scratch copy of the manifest with the wv line> --openstates-core-root <core checkout at d09c2c4c> --ddp-sync-root /opt/ddp-sync` (no write, no rollout).

## 3. The core pin
`check-core-pin-drift.py --image-core d09c2c4cb3512d258638f42eefb941965390be94 --sync-container ddp-sync-ddp-sync-1`: **exit 0**: api-v3 `d09c2c4cb3512d258638f42eefb941965390be94`, ddp-sync loader the same; the scrapers record `527e52e21dd392e9fd763414abd02e1d3e20f926` (reported only). In core at `d09c2c4c`: `grep -c clean_wv_text openstates/cli/text_extract.py` = **0**, and 0 files in the whole `openstates/` tree mention it. I could not test whether #262 (`91ff9c8d`) or #263 (`50bc350b`) are ancestors: those objects are not in the checkout I have (I did not fetch core); the 0 count says #263 is not in.

## 4. The whole-main effect
Agree. Scratch clone (created and deleted): main `d524cd7a` plus #683 (head `00645634`), `git diff --numstat 783cc6c0 HEAD -- jurisdictions.yaml` = **17 added, 1 removed**: the 16 riders (FL 4, IL 7, OPEN-1467 5 header lines) plus the one `wv` line (`diff_cleaner: none  # NEEDS HUMAN REVIEW` replaced by `clean_wv_text`, so 1 added and 1 removed). #683 also touches `PRIMITIVES.md` (7 lines), not the manifest. Nothing else.

Not authorized and not done: everything the request lists. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
