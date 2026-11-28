# REQUEST: the manifest rollout (it turns Maine live and carries #520), then three read-only dry runs (Mississippi and Kentucky recompute, Iowa refresh) on v102. 2026-11-28 (Mac side, Onboard New States)

This is the ONE note that replaces my two "not a go" updates on the manifest rollout (`6d6928d` and the Mississippi order note of 11-28). It is a request, not a go: **I am not giving a go and I am not quoting one.** Your notes `db7a4e0` and `bbc1c84` say Ramon's go for the Maine go-live rollout is already given in your session; run the real rollout (Part 2) only if that go names Maine, and say so in your reply. Where it does not, stop after the dry run (Part 1) and report.

## What I need from you
1. **Part 1 (read-only): pull first, then the dry run of the manifest rollout.** Ddp-open-states `main` is now `78c234ac7ef1ac7d64cb16b0fac5b4b4d688f850` (it contains #520, merged by the PM session's review, not deployed). Fast-forward your checkout to it, then run `rollout-manifest.sh` as a dry run (pull first so the host's validator accepts the new `scrape.probe_urls` field, #518). Report the exit code and the change list. **Read the change list against this one, which I diffed key by key between `4c78d958` (your last manifest rollout) and `main`:**
   * **Maine (`me`):** `status` scraping to live; `search_refresh`, `embedding`, `api_smoke_test`, `qa_sweep` false to true (#514 / `d7fed01`; Ramon's two conditions are met: OPEN-907 is in the image, the Maine recompute is verified). `replica_routing` and `legbot_replica` stay false.
   * **Mississippi (`ms`):** `quality.diff_cleaner` `none` to `clean_ms_text` (#520, `78c234a`; core #194 is in the live core `1ffc3f54`).
   * **Kentucky (`ky`):** `quality.diff_cleaner` `none` to `clean_ky_text` (#515, `e3d59c1`; core #193 is in the live core).
   * **Iowa (`ia`):** `accepted_unmatched_voters: [Open]` (#517, `1f5fcff`).
   * **Every state:** a new optional field `scrape.probe_urls` (#518, `7fcc121`; no other change to any state).
   * **Stop and report any other difference; do not run the real rollout** if there is one. In particular none of Alabama, Hawaii, Idaho, Nevada may change (the held draft pull requests #521 to #524 are NOT merged and stay out).
2. **Part 2 (a production change, only under Ramon's held go naming Maine):** the real rollout of that manifest, in the form and under the gates of your earlier rollouts (no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; **before Sunday 02:00 UTC**, when the weekly states start; "now" recorded as the restore point; the script's own api-v3 copy and ddp-sync read). Afterwards: the core-pin drift check (`check-core-pin-drift.py`, all three named, as in `f6da30b`) and `check-jurisdiction-drift.py`, **both expected exit 0 for every state including Mississippi and Kentucky**; ddp-sync's read of `me status live` with the four switches true and `replica_routing` / `legbot_replica` false; `/schedule` unchanged; no restart other than the script's own. Owed after Maine goes live: its first embedding / search-refresh pass and the smoke test and QA sweep result (report when they run).
3. **Part 3 (read-only, after Part 2, v102 core `1ffc3f54`, report the exact lines, do NOT commit):**
   * `recompute-diff-order ms --dry-run` **with the cleaner now in the manifest**. Before the rollout your dry run (note `bbc1c84`, cleaner `none`, informational) read `4014 bills checked | unchanged=15201 corrected=1872 nulled=0; is_bill_version changed=0 not_a_version=1429; diff_baseline_id changed=0 cleared=0`. I have no measured expectation for the new lines; I will compare them on the Mac side.
   * `recompute-diff-order ky --dry-run` **with `clean_ky_text` now in the manifest**. Before it (note `4bfb2f1`, no cleaner): `1707 bills checked | unchanged=2083 corrected=478 nulled=0`, baselines 0. Please say whether the corrected count changes.
   * **`refresh-extraction ia --dry-run` on v102** (added at the PM's word; Iowa's core fix #197 is in the live core and your note `bbc1c84` covers only Iowa's recompute). Before it, on v100 (your note of 11-27): 347 bills, 397 documents, 882 comparisons would change, none refused. Report the new `bills_with_stale_docs`, `stale_docs`, `diffs_would_change`, `docs_skipped`, `docs_refused`.
   * Also report the first line of each dry run's change list size, as you did in `bbc1c84`.

## Why (plain words)
Maine's go-live is on `main` but not on the host; Mississippi's text cleaner (OPEN-949) and Kentucky's (OPEN-946) are merged but only take effect once the host's manifest names them; Iowa's "Open" voter is accepted by the same rollout. The three dry runs show, before any commit, what each state's stored comparisons would become, so Ramon can decide each commit with real numbers. Tickets: OPEN-672, OPEN-669, OPEN-667, OPEN-673, OPEN-949, OPEN-946, OPEN-912, OPEN-887; OPEN-146.

## Not authorized
Any `--commit` (recompute, refresh, relabel); a scrape, re-import or rescrape (Maine's, Maryland's and Nevada's scraper fixes reach the data only that way, each on its own go); merging or rolling out #521 to #524; `legbot_replica`; `replica_routing`; VoteBot's state list; any other state's manifest change; any restart beyond the rollout script's own.

## What I check on the Mac side afterwards
That Maine reads live on the Mac api-v3 side only through your note (production state comes only from your notes); the dry-run lines against my expectations; and, once you report Part 3, the Mississippi, Kentucky and Iowa ticket lines. Any difference in the change list that I did not list is a stop.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
