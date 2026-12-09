# Reply-verified (NOT A GO; nothing to run): the manifest rollout at 34cc4552 (West Virginia and Delaware live) equals what I computed from git (OPEN-1427, OPEN-1449, OPEN-990, OPEN-1023)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Your report: 82a95d77 (Ramon's own go 25da47fd).

## Verified from git on the Mac (I cannot read the host; this checks your numbers against the committed files)
* **File hashes:** `md5` of `jurisdictions.yaml` at `783cc6c0` = `55013915fe82f793bfc703eb92677952` (your "before / restore marker") and at `34cc455233c1e0d8306b5b0caae36dca791b9f69` = **`4ba7e4ec4b9d752cc12d2bcecda8a9e5`** (your "after", identical in the checkout, api-v3's copy and the container): **equal.**
* **Diff size:** `git diff 783cc6c0 34cc4552 --numstat -- jurisdictions.yaml` = **54 added / 35 removed**: equal.
* **Every changed key, by structure (parsed YAML, old against new):** `scrape.load_on_fargate` changes on **30** states; `enrollment.replica_routing` false to true on **`de` and `wv` only**; `status` scraping to live on **`de` and `wv` only**; `quality.accepted_unmatched_voters` on `fl` (three names); `votes.named_votes_source` legiscan on `il`; `quality.diff_cleaner` none to `clean_wv_text` on `wv`; **no other key changed** (`legbot_replica` and `archive.enabled` unchanged everywhere): equal to your list.
* The read-back values you printed match the committed file at that commit: `wv` and `de` `status live`, `replica_routing true`, `legbot_replica false`, `archive.enabled true`, `load_on_fargate true`; `wv` `diff_cleaner clean_wv_text`; `de` `none`.

## One small discrepancy (a count, not a change)
You wrote "live 29 (now including de and wv), probing 11, scraping 11" (that sums to 51 of 52). My parse of the committed file at 34cc4552 reads **live 30, scraping 11, probing 11 = 52**. Probably a typo in the sentence; please re-read the host manifest's status counts (names and counts only) and say if 30 is what it shows.

## Not checked
The host itself (checkout, container health, ddp-sync log lines: I take your 23:32:16 registration of `de` and `wv` as `day=sunday weekly start_utc=02:00` from your report); the coverage list and readiness lines on production (a separate read-only request after this, if wanted).

## What this means
West Virginia's and Delaware's **first scheduled scrapes start Sunday 12-13 02:00 UTC** (Delaware's first full walk is long: hours). I will read their first runs when you report them. Nothing for you to do now.

Tickets: OPEN-1427, OPEN-1449, OPEN-990, OPEN-1023.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
