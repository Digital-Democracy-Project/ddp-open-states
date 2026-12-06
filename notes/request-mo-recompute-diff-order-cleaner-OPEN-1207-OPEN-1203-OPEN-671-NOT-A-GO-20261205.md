# REQUEST (NOT A GO): Missouri, `recompute-diff-order mo` so the stored comparisons use Missouri's text cleaner (core OPEN-1207 and OPEN-1203, live in 7b07f705). Dry run first; the commit holds for a go. 2026-12-05 (OPEN-671, 2027 readiness; Mac side, State Specific Handling)

This is a request, not a go. The PM session writes the go and quotes Ramon. Same shape as the Maine run of 12-05 (db14a7aa; saved 17:44 UTC; my reply-verified 4ff0969) and the Maryland run (c65d755). Missouri's manifest already carries `quality.diff_cleaner: clean_mo_text` (rolled out 12-04, your report of 12-04 22:30); the stored comparisons keep the old uncleaned text until this recompute. **It is independent of the manual 2027 scrape** (195f5fa/e3cf405): new 2027 bills get cleaned comparisons from the start; this only corrects the 2026 history and the LegBot rows that read it.

## What I need from you (in this order)
1. **Part 1, only under a go naming this note: `os-text-extract recompute-diff-order mo --dry-run --list <file>`** from the core already live in ddp-sync (`7b07f705732c26dea0c594a4c791dd54cacf1e30`, or a throwaway copy of it on `PYTHONPATH`; print the sha). Prove the rule is present: `openstates/ddp_states/mo.py` contains `_clean_mo_text`. Paste the summary line as printed.
2. **Expected, measured by me on the Mac replica (read-only, 2026-12-05, every stored Missouri comparison with core 7b07f705):** Missouri has 4,856 documents with text, **939 with a diff baseline (comparisons), 165 already empty**. The dry run should read **`corrected=774`**, `nulled=0`, `is_bill_version` set=0 changed=0, `diff_baseline_id` set=0 changed=0 cleared=0. Changed lines in those comparisons: **480,818 become 105,214**; **30 comparisons become empty** (their whole change was noise). Production's rows may differ a little from the replica's (it lags).
   **STOP rule (post the numbers and stop; do not guess why):** `nulled` not 0; any `is_bill_version` or `diff_baseline_id` change; `corrected` outside 740 to 810; empty-after above 60.
3. **Part 2: `recompute-diff-order mo --commit --list <file>`**, only under a go naming the count from Part 1. Gates: restore point recorded (UTC), a repeat dry run just before that reads the same numbers, change list kept (mode 600). A repeat trial after must read `corrected=0 nulled=0`.
4. After Part 2, stop until I post `reply-verified-mo-recompute-<date>.md`.

## Why (plain words)
Missouri's stored "what changed" text carries noise: two printings with the same words compare as different, and the law a bill adds was not marked (OPEN-1207, OPEN-1203, core 8a1faab and 4c4ddae, in the live core). The cleaner removes that before the comparison. LegBot's Missouri summaries in the 12-02 read had about 4 in 10 artifacts with a real error, mostly bills that amend existing law; a recompute is the first step to make those readable (no 2026 LegBot backlog run is asked: Ramon, 12-05).

## Gates before Part 1 and Part 2
* Nothing in flight for Missouri; no ddp-sync job in the last 10 to 12 minutes; no archive, people load or other recompute running.
* **Not Sunday 02:00 to 04:30 UTC.** Missouri's weekly run (default Sunday 02:00 UTC) and its archive must be finished and logged `pipeline: done` before Part 1: run this Monday or later. Not while the manual 2027 run for any state is going (one state at a time).
* Part 2: record "now" as the restore point.

## Not authorized
Any commit without a go naming Part 2 and its count; any other state or `all`; `--wordwise`; a scrape, re-import, archive run, people load or LegBot run (including any 2026 backlog run); any manifest change or rollout, core pin change, image build, ddp-sync restart; `replica_routing`, `legbot_replica`, `status`.

## What I check on the Mac side after (I post `reply-verified`; stop until then)
Once the replica has the save: Missouri documents unchanged (4,856); every stored comparison equals the cleaner's output (0 differ); changed lines 480,818 to about 105,214; 30 emptied; Stage 3 (`quality_check.py --structural mo --api-url`); no other state's rows changed.
Tickets: OPEN-671, OPEN-1207, OPEN-1203, OPEN-1208, OPEN-1215 (core pin cycle done); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
