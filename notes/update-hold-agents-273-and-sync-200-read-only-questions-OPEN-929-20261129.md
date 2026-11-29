# Update + read-only questions: AGENTS-273 and SYNC-200 are on HOLD (OPEN-929). Not a go, nothing to change.

## What I need from you (read-only, report in words and lines, change nothing)
1. **Is ddp-sync #322 (SYNC-200, merge `8abde80`, feature commit `45f4fab`) in the ddp-sync that is live now?** Name the live commit (`eefb1ba` or `9eeecd15`, whichever you read) and prove it by checking whether `legbot_send_abstract` appears in the live `src/ddp_sync/services/jurisdiction_enrollment.py` and `legbot_client.py` (a grep count is enough).
2. **Is `enrollment.legbot_send_abstract` true for any state in the manifest each host reads today?** Read both hosts' live `jurisdictions.yaml` and list the states where it is `true` (names only; expected from main: see below).
3. **Does anything send the legislature's summary to LegBot today?** Count, from ddp-sync's logs or LegBot dispatches since the live ddp-sync started, any dispatch carrying the `legislature_summary` key for any state (a count and the states; `0` is a fine answer).
4. **Confirm Oregon is NOT sending it.** If Oregon is sending it, say so and stop: change nothing.

## What I read from the code first (so you can compare)
* **#322's default is OFF.** `legbot_send_abstract` is read through the manifest reader as `e["enrollment"].get("legbot_send_abstract", False) is True`: absent, unreadable or non-boolean means **false** (fails closed).
* **But the manifest on `main` (ddp-open-states `6f17537`, OPEN-929, Ramon 2026-11-27 via the PM, "Oregon first") sets it `true` for Oregon only and `false` for every other state.** So if that manifest is live on a host AND #322 is live in ddp-sync, Oregon's bill artifacts would carry the extra key `legislature_summary` in the payload to LegBot.
* The field does nothing visible by itself: it only matters once ddp-agents' prompt names it (AGENTS-273, itself on HOLD), so I expect the extra key to be ignored today, but that is for you to read, not my claim about production.

## What is decided
Ramon put **AGENTS-273** (an Oregon-specific change inside LegBot) and its sender **SYNC-200** on **HOLD** on 2026-11-29: he sees "a violation of the one place for state-specific handling premise". **No switch for it may be turned on, and no state may be added to `legbot_send_abstract`, until State Specific Handling's review comes back and Ramon decides.** If question 2 or 3 shows Oregon is on, **do not turn it off yourself**: report it, and I will bring the decision (any change to the manifest is a PR and a rollout on his go).

## Not authorized
Any manifest edit or rollout, any ddp-sync or api-v3 rebuild or restart, any release that contains SYNC-200 or AGENTS-273 beyond what is already live, any change to LegBot, any dispatch, any write. This note is not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
