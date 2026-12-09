# Update (NOT A GO; nothing to run): the whole-main manifest expectation for West Virginia (#678), Delaware (#680) and California (#674) after Ramon's 12-09 order "#652 first" (OPEN-990, OPEN-1427, OPEN-1023, OPEN-1449, OPEN-1066, OPEN-1192)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. It amends the "riders" paragraphs of my requests cc6fb15 (West Virginia), 40203b97 (Delaware) and ce8d8a0e / bab62fd (California), after the Minnesota update dd119c2d (scratch merges: #652 head 7b440c05, main ddc76eee).

## What changes
Ramon's 12-09 order: **#652 first, with its own rollout go** (it flips 30 states' `scrape.load_on_fargate` false to true, including `wv` and `de`; 30 lines plus 3 header comment lines; with the Florida #664 4 + Illinois #676 7 riders that is 41 lines), **then #679** (no manifest line), **then each state's draft**.
* **If #652 has been rolled out first:** the host already carries those flips. Then: West Virginia's rollout (#678) shows exactly its own 2 lines (`status` live, `replica_routing` true) and Delaware's (#680) exactly its own 2 lines; California's (#674) still shows its own 21 values, **including its own `scrape.load_on_fargate: true`** (California is probing and is not among #652's 30 flips). The Florida and Illinois riders appear only while they are not yet on the host.
* **If a state draft were rolled out BEFORE #652's rollout** the diff would also show the 30 flips and the 3 header lines (West Virginia and Delaware: their own 2 lines + 11 riders + 33; do not do that: use the order above).
* The go for each state's rollout still names the state, the exact main commit and every rider; **re-run `git diff <host manifest commit> <main commit> -- jurisdictions.yaml` at go time and stop on any line that is not the state's own lines or a named rider.**

## What does not change
Everything else in cc6fb15, 40203b97, ce8d8a0e, 731541eb and 75b37d8e (the order for California: broker `0159` live (done, 2aa142dd), Part 2, the revision, Part 3; no `--fetch-reps`; v160 = `ddp-scrapers-ca:47` as the PM session recorded). Not authorized: unchanged.

Tickets: OPEN-990, OPEN-1427, OPEN-1023, OPEN-1449, OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
