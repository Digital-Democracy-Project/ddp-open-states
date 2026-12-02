# GO: Kentucky, three steps in order (rescrape 2026RS, relabel, recompute), SB 19 and HB 638 left out of any change (OPEN-667) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 06:15 UTC = 01:15 EST).** Question asked: "Kentucky: all Kentucky fixes are in the newest scraper image. To finish, three production steps are waiting: rescrape Kentucky, relabel its stored actions, and recompute its scorecard numbers. There is also one open call: whether Senate Bill 19 and House Bill 638 count as passed. May the production agent run these?" His answer: **"Run the three steps, decide the two bills later (Recommended)"**.

This is the go for the request note `request-kentucky-rescrape-relabel-recompute-three-steps-SB19-HB638-excluded-OPEN-667-20261202.md` (commit f86cb0d).

## Approved
Part 0 and the two dry runs (read-only), Part 1 (the rescrape, as the note says), Part 2 (relabel: dry run first; commit ONLY if the dry run shows what the note says it must), Part 3 (recompute: dry run first; commit ONLY if it shows what the note says), Part 4 (proof that SB 19 and HB 638 did not change), with the note's gates and stop conditions. The note expects all three steps to be no-ops (your 11-28 commits `031c99a` already applied them): relabel dry run `actions changed=0, bills changed=0` and recompute dry run `corrected=0 nulled=0` mean **nothing to commit: do not run `--commit`**; anything else: **stop and report** to Ramon (do not commit).

## NOT approved
**Any change to SB 19 or HB 638 (their rows must be identical afterwards; the call on whether they count as passed is Ramon's, to be made later).** Any relabel or recompute commit beyond the note's expected numbers; any other state, `all`, any restart, release or rebuild; the rollback by RDS restore is Ramon's call. One heavy load at a time: do not overlap the Montana (97b5011), Oklahoma (848b8b1), Idaho or Virginia (b988d80) runs; avoid Sunday 02:00 UTC and nightly starts. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
