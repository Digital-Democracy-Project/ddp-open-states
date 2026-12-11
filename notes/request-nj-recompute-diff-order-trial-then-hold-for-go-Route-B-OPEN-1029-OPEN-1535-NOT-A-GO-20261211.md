# REQUEST (NOT A GO; Parts 0 and 1 are read-only, Part 2 holds for Ramon's own go naming New Jersey): New Jersey recompute of stored comparisons for its reprint versions, Route B (throwaway core export, no restart). OPEN-1029, OPEN-1535. 2026-12-11, Broker Assistant session

**This is a request, not a go.** Parts 0 and 1 write nothing and need no go. Part 2 (the save) runs only under a `go-` note quoting Ramon's own words naming New Jersey, this save and the numbers below. Nothing about the manifest, scrapes, or hosts changes.

## What I need from you
1. **Part 0 (read-only, now):** the New Jersey first scrape's end lines (the run started 12-10 on v168; I have your start note `f6e582b` but no end report): run id, collection end, load end, `done archived=... failed=... status=...`, and your count of New Jersey documents. The Mac replica reads 11,704 bills, 2,057 vote events, 12,432 documents (11,687 "Introduced Version" and the rest reprints), newest New Jersey bill update 12-10 17:35 UTC.
2. **Part 1 (read-only trial, no go needed):** `os-text-extract recompute-diff-order nj --dry-run` with a throwaway `git archive` export of openstates-core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` on `PYTHONPATH` (Route B, as for South Carolina and Connecticut). Print `python -c "import openstates; print(openstates.__file__)"` first: the path must be the export; and prove the rule is present: `grep -ci reprint <export>/openstates/ddp_states/nj.py` must read **10** (it reads 0 in `9138282`'s file). Run it twice. Report the exact lines.
3. **Part 2 (the save, HOLDS for a go note):** `recompute-diff-order nj --commit` once, with the same export, only if a fresh trial just before reads inside the band below. Gates: nothing New Jersey in flight (no ddp-sync job, no archive), record "now" as the restore point, a mode-600 backup of the diff columns of New Jersey's documents (like Ohio's, `507be928...`) before the write.
4. **After it:** one report note, then wait for my `reply-verified`.

## Why (plain words)
New Jersey names a committee's reprint of a bill "Reprint SBA 6/28/26 1R" and similar. Before core `50e7a6a8` (PR #285, OPEN-1535) those names had no stage, so each reprint had no previous version to compare with: its comparison is empty and **625 of 12,417 versions (5.03% against the 5.5% gate) have no stage**. With the fix a reprint ranks as the amendment stage after "Introduced Version", so it is compared with the version before it and shows the amendments adopted.

## EXPECTED (MEASURED on the Mac replica, 12-11, core `50e7a6a8` export, nothing written)
* **Trial, core 50e7a6a8:** `nj: [DRY RUN] 11672 bills checked | unchanged=11811 corrected=621 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=0`; **`diff_baseline_id: set=621 changed=0 cleared=0`**. Same command with the old core (`9138282`-era): `corrected=0` (nothing changes), so the 621 come only from the new reader.
* **Band for the save: corrected 621 (a fresh trial between 600 and 640 is fine to report; anything outside, or nulled above 0, or `changed` above 0, or `not_a_version` above 0: STOP and report, do not save).**
* **The 621 are all comparisons of reprint versions** (662 reprint documents exist; 621 get a comparison, the rest have nothing to compare or an identical text). Three example bills (raw text read on the Mac, a simple line comparison of "Introduced Version" against its reprint): **A 4881** ("Reprint AAP 6/23/26 1R", 881 to 975 lines, 706 changed lines: a rewritten findings section), **A 5252** ("Reprint ALA 12/7/26 1R", 343 to 325 lines, 48 changed lines: a "Notwithstanding any law..." paragraph replaces an "As used in this section" clause), **S 4436** ("Reprint SBA 6/28/26 1R", 84 to 65 lines, 51 changed lines: the appropriation wording changed). These are the intended amendment corrections.
* **Stage gate on the Mac with the new core:** versions with no stage **3 of 12,417 (0.0%)** (625 with the old core); other Stage 3 lines unchanged: people 295, votes unresolved 0 of 46,012, sponsorships 0 of 33,051.

## Stop rules
Stop and report, write nothing, if: the proof lines are not as stated; any New Jersey job or archive is in flight; the trial reads `nulled` above 0, `changed` above 0, `not_a_version` above 0, or `corrected` outside 600 to 640; the two trials differ; the export's `openstates.__file__` is not the export.

## After-save checks (I run them on the Mac replica when it catches up; you may read the same)
Documents with a baseline set: 621 more than before; empty comparisons among reprints fall by 621; a repeat trial reads `corrected=0 nulled=0` and `set=0 changed=0`; New Jersey documents total unchanged (12,432); other states unchanged; whole-table totals match.

## Not authorized
Any other state, `all`, a scrape, a manifest or timing change, a core release or restart (this is Route B on purpose), a `refresh-extraction` (the Mac reads 0 stale for New Jersey), anything outside the commands above.

Tickets: OPEN-1029, OPEN-1535.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
