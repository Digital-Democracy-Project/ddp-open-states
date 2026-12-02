# GO: the Virginia relabel --commit (1,112 actions + 3 bills, core #222, OPEN-1078, OPEN-1080) and the checks after it -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 05:49 UTC = 00:49 EST).** Question asked: "Virginia scorecards: the new rule (count the last passing vote in each chamber) is already live. Two more Virginia steps are waiting on you. First: relabel about 1,112 old action lines from blank to 'passing' on 3 bills (a trial run was done; nothing written yet). Second: 21 bill-chambers on 13 tracked bills now count a different vote than the old rule did; 40 of 146 legislators are affected (16 flip yes/no, at most about 4 points each). Do you approve both?" Option I recommended: "The production agent runs the relabel for real, and the changed counted votes on the 13 bills stand as the rule (it is already live for them). Then the stage check is re-run." His answer: **"Approve both (Recommended)"**.

This is the go for the request note `request-virginia-relabel-commit-1112-actions-3-bills-core-222-OPEN-1078-20261202.md` (commit 600f5c5).

## Approved
* **Part 0** (read-only, re-run the dry run, baselines, gates), **Part 1** (the silent window and the single `--commit` exactly as the note says: all three sessions in one run, no `--session`, **`--expect 1115`** as the note explains: 1,112 actions + 3 bills; all-or-nothing, do not retry with another `--expect`; then the second dry run must read 0), and **Part 2** (the read-only checks after, pasted exact lines), on core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`, with the note's gates and stop conditions unchanged. The changed counted votes on the 13 tracked bills (21 bill-chambers, 40 of 146 legislators) are approved by Ramon as the expected result, not a stop.

## NOT approved
Everything in the note's "Not authorized" list: any other state, any `--session` run, `all`, or another `--expect`; a recompute, a scrape, a load or a rescrape of Virginia; any broker backfill or write; the manifest rollout; any rebuild, restart or image change. The rollback (`--undo`) is run ONLY if Ramon asks, never on your own judgement. Voatz untouched.

## Gates
Virginia has no run in flight and none about to start; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) and not Sunday 02:00 UTC; the note's other Part 0c gates. The broker release 7459bf5f and the Missouri sample have their own ordering: you decide the order of production steps by their gates, and tell Ramon in session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
