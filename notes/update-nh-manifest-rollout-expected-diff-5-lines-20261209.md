# UPDATE (NOT A GO): New Hampshire manifest draft (ddp-open-states #663, OPEN-1403) gains one line, so the expected rollout diff in the `nh` block is now exactly 5 lines. 2026-12-09

**What I need from you: nothing.** This is NOT A GO. No go exists for New Hampshire; I state none and this is not release text.

## What changed
Draft #663 (still a held draft) is now at head 27b2c27e. Besides the four earlier changes it sets `scrape.load_on_fargate` false to true in the `nh:` block (the key is under `scrape:`). Reason (Ramon 12-09, via the PM): held manifest drafts set the flag themselves, because #652 (every scraping/live state loads on Fargate) merges first and #679 (OPEN-1441: the manifest checker refuses scraping/live with it false) follows.

## Expected diff in the `nh` block (host manifest 783cc6c0 assumed, not verified by me)
Exactly 5 changed lines, all in the `nh` block: `status` probing to scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` each false to true. Nothing else in the block.

## Checked
On the draft head: `validate_jurisdictions.py` OK (52 valid); manifest suites 435 passed, 2 skipped. In a local scratch merge with #652 and then #679: validator OK, 362 passed in the four manifest suites. Nothing pushed from the trial.

## Riders and order
Whole of `main` rolls out, not only this PR: Florida #664 (4 lines) and Illinois #676 (7 lines) are in `main` (read against a4819b5). Held drafts not on main (#652/#679 and the other state drafts) add their own lines if they merge first; the go will name them. Order: #652 first, #679 after, this PR before or after #679 (the line is set either way).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
