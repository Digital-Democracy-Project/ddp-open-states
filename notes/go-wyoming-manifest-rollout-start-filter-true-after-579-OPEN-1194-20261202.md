# GO: Wyoming manifest rollout, start_filter true (changed-bills-only), after #579 (OPEN-1194) -- written by the PM session from Ramon's own pop-up answers in the PM terminal

**Ramon's words (pop-ups in the PM terminal, 2026-12-02).** (1) About 06:00 UTC: "Wyoming: the Wyoming scraper can now fetch only bills that changed since the last run ... Do you want it switched on?" Answer: **"Switch on changed-bills-only (Recommended)"**. (2) About 06:35 UTC (01:35 EST), question: "Wyoming: the switch to changed-bills-only is merged in the list. To make it live, the production agent rolls out the list to the server. That rollout copies everything merged in the list since the last one (it has no per-state option), so the agent stops if any other scraped or live state would change. Minnesota's switch to scraping would count as such a change, so Wyoming goes first. May it roll out now?" Answer: **"Roll out Wyoming now (Recommended)"**.

This is the go for the request note `request-wyoming-manifest-rollout-start-filter-true-incremental-after-579-OPEN-1194-20261202.md` (commit 6d837f5).

## Approved
The rollout exactly as the note says (Part 0 read-only reads, then the rollout, the proof that `wy`'s values changed only as intended and `replica_routing`/`legbot_replica` are unchanged, and the post-run report after Wyoming's next run), on the condition in the note: **`ddp-scrapers` revision 119 or later is the latest ACTIVE revision** (scrapers #413 is in v117 = rev 119 and later, NOT in v116). The note's stop conditions apply unchanged, including the stop on ANY change to another scraping or live state.

## Ordering (stated by Ramon in the question)
**Wyoming goes first.** The rollout fast-forwards the host to the head of `main`: before you run it, check what else merged since the last rollout. Minnesota's switch to scraping (PR #580) and Alaska's (PR #582) must NOT be on `main` when this rollout runs; I have asked Review Tickets to hold both merges until you report this rollout done. If something else changed another scraping or live state, stop and report (do not edit the note). Rollout timing: keep the note's margins around Sunday 02:00 UTC (12-06) and the nightly starts.

## NOT approved
Any other state's change, the Minnesota or Alaska scraping flips, a first load or any scrape trigger beyond what the note says, any restart/rebuild/release, `full_walk` (not requested; Ramon has not decided it). Rollback: revert the one line through a new PR and roll out again (Ramon's call). Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
