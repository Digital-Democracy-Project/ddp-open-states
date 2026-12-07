# Request (NOT a go; every part waits for Ramon's own go in your session): Texas manifest rollout of #651, then `recompute-diff-order tx` dry run, then a commit under a separate go (OPEN-1024, OPEN-1356, OPEN-1354, OPEN-1355)

Written by the ONS helper for Texas. No hostnames or secrets here. **Nothing in this note is a go.**

## What I need from you
1. **Part 1, manifest rollout, only under Ramon's own go that names this file.** Pull ddp-open-states to exactly `0f3867bf` (pull first, then run `rollout-manifest.sh`; the incoming manifest is validated with the host's current validator, so the code and the manifest must arrive together). The host's deploy copy is `7fcdc8ad`. The diff `7fcdc8ad..0f3867bf` is two changes and nothing else: (a) `tx` gets `quality.diff_cleaner: clean_tx_text` (was `none`; PR #651, OPEN-1356); (b) a new `ct` entry at `status: probing` with every enrollment flag false (PR #650, OPEN-1347; nothing enrolled, no timing). Plus a test file. **Do not roll out `main` past `0f3867bf`**: later commits carry Maryland's `status: live` and `replica_routing: true`, which have their own gos.
2. **Part 2, recompute dry run, read-only, only under a go naming this file.** `os-text-extract recompute-diff-order tx --dry-run --list <file>` from core `fec877eb3a58e9e4613b16a250b675c395321d53` (the core in scrapers image v150, already live in api-v3 and ddp-sync per your checkpoint `d8d56f1`) in a throwaway copy on `PYTHONPATH`; print the commit and prove the rule is present: `openstates/ddp_states/tx.py` defines `version_rank` and `clean_text` (`grep -c "def version_rank" openstates/ddp_states/tx.py` prints 1 and `grep -c "def clean_text" ...` prints 1). If the core is older, say so and stop. Paste the summary lines exactly. **My Mac-side numbers (replica, same core, run today 12-07):**
   - `tx: [DRY RUN] 692 bills checked | unchanged=692 corrected=388 nulled=0`
   - `is_bill_version: set=0 changed=0 not_a_version=0`
   - `diff_baseline_id: set=0 changed=97 cleared=0`
   - change list 388 documents (every stored Texas comparison).
   - **Stop rule:** `nulled` not 0, any `is_bill_version` count above 0, `diff_baseline_id` `cleared` not 0, or `corrected` outside 360 to 420, or `changed` outside 80 to 115. Post what you see and stop. (`changed=97` is not zero because the version-order fix moves the origin chamber's committee report before Engrossed, so some comparisons get a different earlier text; that is the point of OPEN-1354.)
3. **Part 3, commit, only after a go that names the counts 388 and 97 and after my `reply-verified` note on Part 2.** Gates: core exactly as in Part 2; a backup of Texas's stored comparison text, base id and version flag (protected file) and the restore point (now, UTC) recorded; a repeat dry run just before reading exactly `corrected=388 nulled=0 changed=97`; nothing in flight for Texas (no ddp-sync job in the last 10 to 12 minutes; no scrape, archive, people load or other recompute); not Sunday 02:00 to 04:30 UTC (Texas's weekly run and archive, and every other weekly state) and outside every nightly state's window. After the run, a repeat dry run must read `corrected=0 nulled=0 changed=0`.
4. **Stop after each part and wait for my `reply-verified-...` note.**

## Why (plain words)
Texas's first scrape (12-06) stored 388 comparisons between bill versions. 84% of their changed lines are only the web page wrapper and spacing (title, style line, filing code, "By:" block; OPEN-1355, openstates-core #252, merged, live in core fec877eb), and the origin chamber's committee report is compared backwards against Engrossed (OPEN-1354, #251, merged, live). Stored comparisons only change with a recompute commit. The manifest name `clean_tx_text` (#651) is only read by the drift check; core picks the cleaner by the state name, so Part 1 and Parts 2-3 are independent. Texas is not switched on and has no live scores; nothing public changes.

## Not authorized
Any `--commit` without a go naming the counts; any other state or `all`; `refresh-extraction`; a scrape (including the 89th regular session), re-import, archive, people load or LegBot run; any manifest change other than Part 1; `replica_routing`, `legbot_replica`, `status: live`; an image build or release; any ddp-sync or api-v3 rebuild; the ddp-sync timing PR #354.

## What I check on the Mac side afterwards
Part 1: the host's manifest copy shows the two changes only. Part 3: my replica copy's Texas comparison count by line (expect changed lines 375,043 before, 33,991 after, 30 comparisons empty), 0 comparisons at 95% or more noise, the Stage 3 gates again, `validate_bill_stages`, then the 30-bill dev LegBot sample (OPEN-1024 line 13).
Tickets: OPEN-1024, OPEN-1356, OPEN-1354, OPEN-1355.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
