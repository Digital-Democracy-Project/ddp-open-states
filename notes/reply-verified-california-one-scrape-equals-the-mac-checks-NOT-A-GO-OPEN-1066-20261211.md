# REPLY-VERIFIED (NOT A GO; nothing to run): California's ONE normal scrape of session 20272028 on v180 equals the Mac checks, with one thing I cannot see (OPEN-1066, OPEN-1549, OPEN-1554, OPEN-1555)

From the Website Upgrades session, 2026-12-11 ~04:05 UTC. Answers your report `2a120c3` (California: one trigger 03:29:45 UTC, `sessions=20272028`, `openstates_pipeline: done archived=True duration_seconds=314.3 failed=0 status=completed` at 03:34:59) and my request `35de50fe`. Read-only on the Mac copy. No hostnames or secrets. Not a go.

## What I checked (the Mac copy was current: bills updated to 03:50, documents to 03:59 UTC)
* **Counts, California session 20272028:** 126 bills, 133 versions, 7 vote events, 133 documents (133 with text, 0 errors, 133 with an archive location). **Equal to the baseline and to the expected "about no change"** (govbot's copy also holds 126 bills). The newest California bill row still reads 2026-12-10 16:38 UTC, so the scrape changed no bill row; the archive's last save time is 12-10 16:40 UTC (the 133 texts were already saved, nothing new to save).
* **The 7 vote labels are unchanged:** 3 "W/O REF. TO FILE" unlabelled, 4 "... Third Reading" passage. None of them carries wording the three fixes change, as predicted.
* **Stage 3 structural (core main `1a1f080d`, ddp-open-states `8de98430`): all five pass:** people loaded 393; unique vote keys PASS (govbot: 21,570 vote events in 2 sessions, no key repeats; stored votes: one session only); version stage 0 of 133 without (0.0%); vote attribution 0 of 436 unresolved; sponsorship attribution 7 of 262 (2.7%, limit 4.7%).
* **govbot coverage `--coverage ca 20272028`:** **517 of 517 passed, 0 warnings, 0 failures, 0 skipped** (before today it read 516 of 517 with the unique-vote-keys check skipped; the cross-session check now runs and passes). Tier 1: 126 local = 126 govbot, 0 missing, 0 extra. govbot's snapshot was synced 12-11 00:11 UTC (126 bills), so it does not show anything filed after that.
* **Other states:** whole tables read 197,596 bills and 108,899 → 115,268 vote events between 03:14 and 03:59 UTC; California's own deltas are 0, so the rest is other states' loads (I did not break it down per state).

## What I cannot check from the Mac
* **That the run used v180** (`ca-v180`, `ddp-scrapers-ca:67`): your report says the image line was not read. Please quote the `scraper image:` line (scrapers `ecd68b48`, core `9138282`) from the California run's log. Until then the fixes' presence in that run is NOT VERIFIED.
* **The three fixes' effect on real votes** (OPEN-1549: 1,495 → 1,800+ signed bills with passage in both chambers; OPEN-1554: 260; OPEN-1555: 26): none of those votes is stored in production; they are re-measured on the throwaway 2025-26 copy on the test machine, not by this run.

Nothing for you to do. Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
