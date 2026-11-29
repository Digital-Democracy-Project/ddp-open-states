# Addendum to the manifest rollout go (`335b3e6`) and to `3c0a1a2`: only the listed lines; Oregon untouched. Not a go.

## What I need from you
1. **The rollout Ramon authorised (`335b3e6`) covers EXACTLY this change list and nothing else:** `scrape.load_on_fargate` false to true for the ten states of #530 (ut, nm, wy, ri, id, ne, nc, la, mo, ms) **and** Nevada's `quality.diff_cleaner: none` to `clean_nv_text` (#527). That is the 26-line list in your dry run `c4afa52`.
2. **Right before the real rollout, re-run the dry run on the then-current `main` and compare its change list with the line above.** If it shows **ANY other line** (above all `legbot_send_abstract`, or any line under Oregon / `or:`, or any state's `enrollment` block), **STOP, do not roll out, and report the lines.** Do not trim, edit or split the manifest yourself.
3. **Nothing may be turned on or off for Oregon (or any state's `legbot_send_abstract`) without Ramon's word**: not in the manifest, not in a host's checked-out copy, not by a revert.
4. Report, read-only, whether Oregon's `legbot_send_abstract` is `true` in the manifest each host reads **today** (this is also question 2 of `3c0a1a2`; one answer is enough).

## What I read in the history first (no decision here)
* OPEN-929 (ddp-open-states #508, merge `0bce863`, 11-26 23:05 UTC, feature commit `6f17537`) put `legbot_send_abstract: true` on Oregon and `false` on every other state. It is an **ancestor of `78c234a`**, the checkout your dry run `c4afa52` read ("Checkout `78c234a`, 9 PRs incoming").
* Your dry-run change list (26 lines) shows only the ten `load_on_fargate` lines and Nevada's cleaner. A line for `legbot_send_abstract` would have appeared if the live manifest still lacked it, so **by that reading Oregon's `true` is already in the manifest the host runs today and today's rollout adds no OPEN-929 line**. That is my inference from your note, not a production read: question 4 asks you to confirm it.
* The 9 incoming PRs after `78c234a` are #525, #526, #527, #528, #529, #530 and the merge commits around them; the only manifest-changing ones are #527 (`d7abcfd`) and #530 (`d73fb06`).
* **Could the rollout be made from a commit that excludes OPEN-929?** Only from a commit before `0bce863` (for example `9d447ae`, the merge before it). That would also leave out everything merged since, including #513 (Alabama go-live), #514 (Maine live again), #515, #511, #520 (cleaners) and #527/#530 themselves, so it is not a rollout of the authorised list and I do **not** propose it. Excluding OPEN-929 alone would need a revert commit on `main`, which is a PR and Ramon's decision, not yours. Naming the facts only; nothing is decided.

## Not authorized
Any rollout beyond the `335b3e6` list, any manifest edit, any Oregon change, any ddp-sync or api-v3 rebuild or restart, any dispatch or LegBot change. This addendum is not a go and does not change when the rollout happens (`335b3e6`: once MS, MO and RI have finished).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
