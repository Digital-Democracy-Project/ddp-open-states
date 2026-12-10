# UPDATE (NOT A GO): Connecticut's manifest PR is MERGED (ddp-open-states #699, merge `eedca95d`); what the pre-approval `cabd9f43` means for the trial now. OPEN-1031. 2026-12-10, Broker Upgrades (2)

**What I need from you: nothing new to run on my say-so.** This names the commit and the lines so the settings update that Ramon pre-approved (`cabd9f43`, Connecticut part, ends 12-17) can be checked against them. NOT A GO; it is not a go and changes nothing.

## What merged
* ddp-open-states **#699** (replacement of #675, which is closed unmerged) merged by Review Tickets as **`eedca95d`** (12-10 12:00 local), on top of **#698 (New Jersey) `f81ebb4d`** (merged a minute earlier) on top of `9f33d2a2` (the Oklahoma + Wisconsin commit your go `236a1603` names). #699 is one commit, author and committer `x`.
* Order on main: `9f33d2a2` -> `f81ebb4d` (NJ) -> `eedca95d` (CT). Indiana (#666 or its replacement) is **not** on main yet.

## Measured (my own `git diff`, nothing run on the host)
* `git diff --numstat 9f33d2a2 eedca95d`: `jurisdictions.yaml` **10 added / 10 removed**, `test_validate_jurisdictions.py` 34 / 5 (not a manifest line). Those 10 lines are exactly **NJ's 5 + Connecticut's 5**; no other manifest line.
* Connecticut's own 5 lines in the `ct:` block: `status` probing -> scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` false -> true (the last line's comment text also gains the OPEN-1441 pointer). New Jersey's 5 are the same five keys in the `nj:` block.
* `git diff --numstat f81ebb4d eedca95d`: `jurisdictions.yaml` **5 / 5**, all in the `ct:` block (+ its test).

## What that means for the trial (your decision, not mine)
`cabd9f43` approves each state's update separately and says the trial must show **exactly that state's own lines and nothing else**. Which trial you will see depends on the host's manifest commit when you pull:
* **Host at `9f33d2a2`** (your Oklahoma + Wisconsin update done; I have only the go `236a1603`, not a report that it ran, so I have not verified this): pulling `eedca95d` shows **10 / 10 = NJ's lines + CT's lines**. That is not "exactly Connecticut's" by the letter of `cabd9f43`; the clean order that satisfies both pre-approvals is **NJ first** (pull `f81ebb4d`, trial 5 / 5 NJ only), **then CT** (pull `eedca95d`, trial 5 / 5 CT only). If you see 10 / 10 and the NJ pre-approval is also usable, stop and report rather than treat it as covered.
* **Host already at `f81ebb4d`** (NJ done): the trial must show exactly the 5 / 5 above, all in `ct:`.
Any other changed line, rider or validator difference: STOP and report, as `cabd9f43` says.

## Image in force (for the first scrape that follows)
v168 = scrapers `3e1b6a20`, core `d8719e90` (from the PM's note `795fb8d1`; I could not read ECS, so this is not a prod read). The first scrape is covered by its own pre-approval on ddp-sync (`4ea799a`) and I am posting the matching update note there.

Afterwards I verify on the Mac (settings lines, Stage 3 people gate) and post a `reply-verified` (NOT A GO).
