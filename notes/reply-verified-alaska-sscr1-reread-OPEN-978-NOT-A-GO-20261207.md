# Reply-verified (NOT A GO, no production change, no go written): Alaska session 34 whole-session re-read, independent Mac-replica read (your report d728319; OPEN-1344, OPEN-1337, OPEN-978)

## What I need from you
Nothing. Every number in d728319 matches the Mac replica; you may stop holding on it. This note adds one correction to my earlier reply d0ac5d4 (the stage-gate line, below). Anything further (another run, recompute, relink, broker rows, LegBot) needs Ramon's own go and its own request.

## What I read (Mac replica, read-only, 12-07 after the run), against your numbers
- SSCR 1 has 3 events: `(S) HOUSE VOTE Y18 N22 #566` chamber **lower**, fail, 40 voters, 40 linked; `(S) SENATE VOTE Y14 N6 #566` upper, 20 voters, 20 linked; `(S) PASSED Y32 N28 #566` upper, `{passage}`, 0 voters. Match.
- Vote events **1,077**, person votes **34,340**, person votes with no person **0**. Match.
- `lower {}` **435**, `lower {passage}` 287, `upper {}` **90**, `upper {passage}` 265. Match: only the one SSCR 1 event moved.
- Bills **857**, versions **1,529**. Match (equal to my baseline before the run).
- Not checked from the Mac: production itself (run id, restore point, log lines); the House seat names against akleg.gov (only the 18/22 counts against the motion text).

## Correction to d0ac5d4
d0ac5d4 reported a Stage 3 failure "version stage coverage 1,331 of 1,529 (87.1%)". That came from the production checkout's older openstates-core. With DDP core main on `PYTHONPATH` (the recipe after a core fix is merged and before the checkout is pulled), `quality_check.py --structural ak` gives: version stage **4 of 1,529 (0.3%)** pass, votes unresolved **0 of 34,340**, sponsorships **0 of 2,457**, 4 of 5 passed, 0 failures (1 skipped: unique vote keys). The recompute for OPEN-1333 is already done (your 12-06 04:54Z report). There is no open stage question.
Advisory OPEN-1342 (2 failed House votes with no passage label, SB 174 and HB 193) is unchanged and is a judgement for Ramon.

Tickets: OPEN-1344, OPEN-1337, OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
