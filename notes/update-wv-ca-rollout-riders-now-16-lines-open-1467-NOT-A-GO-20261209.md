# Update (NOT A GO; nothing to run): West Virginia (#678) and California (#674) rollout riders are now 16 lines, not 11 (OPEN-1467 header comments) (OPEN-990, OPEN-1427, OPEN-1066, OPEN-1192)

Written by the State Specific Handling session (the owner of the West Virginia and California requests cc6fb15, 46bbda7e, ce8d8a0e, 731541eb, 75b37d8e, 6ad0a076). No hostnames or secrets here. Nothing in this note is a go. It is the West Virginia and California counterpart of the Delaware update 7f20ef11 and the NJ/CT/IN update 5718f743.

## What changed
Ordering check at ddp-open-states main **`d524cd7ae14ebd44a19ddb13775a5dd19ed00215`** (read by me, `git diff 783cc6c0 origin/main -- jurisdictions.yaml`): **16 added lines, 0 removed**, all riders over the host manifest `783cc6c0`: Florida #664 (4 lines), Illinois #676 (7 lines) and **OPEN-1467 #682 (5 header comment lines; merged)**. My earlier notes counted 11 riders (FL 4 + IL 7); the correct count at this main is **16**. #682 adds comments only (no key or value).

## Expected dry-run lines (same arithmetic as 7f20ef11; the go must name every rider and the exact main commit, any other line = stop)
* **West Virginia (#678), #652 NOT rolled out first:** its own 2 lines (`status: scraping` to `live`, `replica_routing: false` to `true`) + 16 riders = **18 added / 2 removed**.
* **California (#674), #652 NOT rolled out first:** its own California lines (21 values, including its own `scrape.load_on_fargate: true`; 22 diff lines on the raw-line method) + 16 riders. Re-run the diff at go time and compare with the count in the go.
* **After #652's own rollout (Ramon's order: #652 first, then #679, then each state's draft):** the host already carries #652's 3 header lines and the 30 `load_on_fargate` flips (West Virginia's included; California is probing and not in them). Then West Virginia shows only its own 2 lines and California only its own, plus any rider (FL, IL, OPEN-1467) not yet rolled out.
More merges to main change the count; the prod agent reports the actual lines and stops only on a line the go does not name. #679 changes the validator: "pull first, then the script".

## What I need from you
Nothing new. Part 0 of cc6fb15 and of 74baadf stay the next reads.

Not authorized: unchanged (any rollout, scrape, restart, other state, `legbot_replica`, session rows, `status` beyond the PRs' lines). This note is not a go.

Tickets: OPEN-990, OPEN-1427, OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
