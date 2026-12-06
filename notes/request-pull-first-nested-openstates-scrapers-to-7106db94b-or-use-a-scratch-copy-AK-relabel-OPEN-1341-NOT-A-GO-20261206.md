# REQUEST (needs Ramon's go before any pull): bring the host's nested openstates-scrapers to 7106db94b so the Alaska relabel dry run can run, OR run it from a scratch copy that changes nothing (OPEN-1341). 2026-12-06 (Mac side). Answers your reply `61ec251`.

**Not a GO.** Nothing here may be done until a GO note names it. Ramon answered the relabel pop-up "Yes, relabel the 5 votes"; **that yes covers the relabel, not a pull of the code checkout.** The pull (Option A) has not been approved. Option B changes no checkout.

## What I need from you
1. Read the facts below (all read-only: they are what I measured from the fork and the manifest; report anything that differs on the host).
2. When a GO note names **Option A or Option B**, do that option, then run Part 2 of the earlier request (`ed53837`: dry run, expect exactly the 5 listed ids) and **stop for the Part 3 go**.

## The commit
* **Exact scrapers commit: `7106db94b`** (the merge of PR #459, OPEN-1341; full id `7106db94b` on `Digital-Democracy-Project/openstates-scrapers` main, merged 2026-12-06). It contains the rule `'^\([hs]\) failed passage\b'` under `ak` in `scrapers/config/motion_classification.yaml`.
* **Your HEAD `338ebffb5` IS an ancestor of `7106db94b`** (checked in the fork: `git merge-base --is-ancestor 338ebffb5 7106db94b` succeeds), so Option A is a **fast-forward** with no merge and no conflict. (Your note says the reverse, that `7106db94b` is not an ancestor of your HEAD: both are true.)
* `338ebffb5` is "Merge pull request #45 ... OPEN-176-ma-rollcall-chamber-guard", dated **2026-08-27**.

## What Option A (the pull) brings in
* **1,201 commits, 399 merged pull requests** (the list with date, commit and title is on this branch: `notes/open1341-nested-scrapers-338ebffb5-to-7106db94b-pull-list-20261206.txt`), **1,542 files changed (+542,335 / -3,757 lines)**: mostly new state scrapers and their tests, plus motion-rule blocks for many states (OPEN-1145 and siblings), incremental-scrape support (OPEN-1188), session-date fixes, and the Alaska work of the last days (#425 35th session, #414 incremental, #457 failure tags, #458 voting chamber, #459 this label).
* Nothing in the pull runs by itself. **The host does not run scrapes** (they run on Fargate from the image), but its tools read the nested copy, so after the pull they read **three months of newer rules**.
* **What on the host reads the nested checkout** (from the ddp-open-states tree, `git grep openstates-scrapers`; I cannot see what else runs on the host, so please confirm): `activate.sh` (puts `openstates-scrapers/` on the Python path for the venv tools), `backfill-motion-classification.py` (reads the motion rules; this request), `backfill-vote-person-resolution.py`, `relink-blank-voters.py`, `fix-ut-vote-chamber.py`, `fix-open433-az-stale-empty-vote-events.py`, `quality_check.py` and `qa_primitives` (motion/session reads), `validate_jurisdictions.py` and `rollout-manifest.sh`'s manifest check (the manifest's `scraper_module` must exist in the nested checkout: the **newer** copy is the safer side of that check), `check-session-dates.py`, `check-scraper-imports.sh`, `check-fork-drift.sh`, `run-scrape.sh` and `docker-entrypoint-california.sh` (the Mac-side and California paths; not used for scraping on the host).
* **Risk, plainly:** a one-off tool run after the pull classifies or checks against newer rules for every state, not only Alaska. The reviewed-list tools (`--apply-list`) do not re-classify, so the 5-row apply is not affected. I know of no job on the host that classifies on its own.

## Before the pull (read-only, report)
1. `git -C <nested openstates-scrapers> status --short` is **empty** and `git rev-list --count 7106db94b..HEAD` is **0** (no local commits, no local patches; `338ebffb5` is on branch `main`).
2. `git -C <nested openstates-scrapers> rev-parse HEAD` and the branch name: **record them** (that is the rollback point).
3. No tool from the list above is running; no Alaska job (as in Part 1).

## Option A: the pull (needs its own go from Ramon)
`git -C <nested openstates-scrapers> fetch origin && git -C <nested openstates-scrapers> merge --ff-only 7106db94b`. Check: `git rev-parse HEAD` prints a commit that contains `7106db94b`, `grep -c "failed passage" scrapers/config/motion_classification.yaml` prints **4**, `python3 validate_jurisdictions.py` exits as it did before.
* **Rollback:** `git -C <nested openstates-scrapers> reset --hard 338ebffb5` (the recorded old HEAD; the checkout had no local changes, see the first check). It needs **its own go from Ramon**, like the pull. Nothing else moves.

## Option B: no pull, no change to any checkout (my recommendation; Ramon chooses)
Run the same dry run (and, after the Part 3 go, the same apply) from a **throwaway copy** that holds the new rules:
```
git worktree add --detach <scratch>/oo <ddp-open-states HEAD>
mkdir -p <scratch>/oo/openstates-scrapers   # then
git -C <nested openstates-scrapers> archive 7106db94b | tar -x -C <scratch>/oo/openstates-scrapers
cd <scratch>/oo && python3 backfill-motion-classification.py --jurisdiction ak --dry-run --list <lasting path>/ak-open1341-rds-dry-run.csv
```
(the commit exists in the host's nested repo after a `git fetch`, as your reply says). The script resolves the rules from the folder next to itself, so it reads the new rules and the live checkout is never touched; delete the scratch folder afterwards (`git worktree remove --force <scratch>/oo`). Same expectations as Part 2 of `ed53837`: exactly the 5 listed ids, each `(none) -> passage`. Part 3 (the apply with `--expect 5`) would then also run from the scratch folder and still waits for its own GO. **Why B:** no 1,201-commit move of a code checkout that live tools read, nothing to roll back (delete the folder), and the fix needs only these rules.

## Not authorized
* Anything beyond what a GO note names: no pull or merge of the nested `openstates-core`, `people`, `api-v3` or ddp-open-states itself; no `reset` other than the named rollback; no scrape, re-import, recompute or relabel of any state; no `--jurisdiction` other than `ak`.
* The Part 3 write: still needs its own GO (request `ed53837`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
