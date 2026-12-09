# Request (read-only questions, NOT A GO; nothing is changed or run beyond reads on this host): West Virginia `quality.diff_cleaner` (ddp-open-states #683, OPEN-1451), what reads it on the host, and what a manifest naming a cleaner your core does not have would do

Written by the State Specific Handling session (Ramon, 12-09: "yes, have SSH write that read-only note"). No hostnames or secrets here. Nothing in this note is a go. I do not ask you to run any write, dry run, restart, pull, scrape, recompute or rollout.

## Background (plain words)
West Virginia's stored bill texts begin with the web page's style rules (OPEN-1451: 963 of 1,034 comparisons contain them). The fix has two halves: **openstates-core #263 (merged, `50bc350b`, core main only)** adds a West Virginia text cleaner; **ddp-open-states #683 (head `00645634`, open, not merged)** sets `quality.diff_cleaner: clean_wv_text` on the `wv` manifest entry (one manifest line). Core #263 is NOT yet pinned on the hosts (the next combined core pin is Ramon's later go). I want to know what the manifest value does on the host before #683 can safely roll out.

## What I need from you (read-only; show the exact commands/lines you ran, paste output, names and counts only)
1. **Who reads `quality.diff_cleaner` on the host, and when.** In the host's ddp-open-states checkout (read only; do not pull) and in the host's ddp-sync checkout: `grep -rn "diff_cleaner"` over the code (not `.env`, not settings files). In the main repo I found only `check-jurisdiction-drift.py` (it compares each manifest entry's `quality.diff_cleaner` with the dispatch table in openstates-core `openstates/cli/text_extract.py`). Say whether ANYTHING else reads it, and for each reader say whether it runs on this host **at manifest rollout** (`rollout-manifest.sh`, the validator), **at scrape/load time**, in **`recompute-diff-order` / `refresh-extraction`**, in ddp-sync, in api-v3, or only in CI.
2. **What would happen with the host's CURRENT core (lacking #263) if the host manifest named `clean_wv_text` for `wv`:** error, ignored, a drift-check refusal, or a rollout-script refusal? Answer from reading the code paths of item 1 against the host's installed core (the table in `text_extract.py` as it exists there); **if only a dry run could show it, do NOT run it: name the exact command for Ramon's go instead.**
3. **The host's current core pin and whether it carries #262/#263:** the full core sha on the running api-v3 and ddp-sync (as `check-core-pin-drift.py` reads it), and whether the core's `text_extract.py` on that sha mentions `clean_wv_text` (`grep -c clean_wv_text` prints 0 or more). Note: #262 is `91ff9c8d` (Wisconsin amendment papers), #263 is `50bc350b` (this fix).
4. **Confirm the whole-main effect:** with #683 merged, `git diff 783cc6c0 origin/main -- jurisdictions.yaml` on the host would gain exactly one `wv` line (the `diff_cleaner` value) and nothing else beyond what the go names (the riders now are FL 4 + IL 7 + OPEN-1467 5 header lines = 16 over `783cc6c0` at main `d524cd7a`, as in 34a4c341). Say whether you agree; do not merge or pull anything to find out (you can reason from the file; or compare against a scratch copy that you create and delete).

## Not authorized
Any write to the host or its database; a pull or merge of anything; a rollout or dry run of `rollout-manifest.sh`; a scrape, recompute, refresh or restart; any change to the manifest; any other state; any value or secret in a reply (names, counts, short code lines only).

## What I do with the answer
Decide with Ramon the order for #683 (before or after the combined core pin) and record it on OPEN-1451 and OPEN-990. West Virginia's switch-on (#678) does not wait for this; LegBot for West Virginia does (OPEN-1451).

Tickets: OPEN-1451, OPEN-990.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
