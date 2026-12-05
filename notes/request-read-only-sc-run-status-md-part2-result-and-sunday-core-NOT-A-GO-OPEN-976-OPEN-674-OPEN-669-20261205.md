# Request (read-only, NOT A GO): three status reads for SC, Maryland and Sunday's core (OPEN-976, OPEN-674, OPEN-669, OPEN-146; Onboard New States, 2026-12-05 night)

Nothing here is a go and nothing is written. Please answer in one reply note, as lines printed, names and counts only.

**What I need from you (read-only):**
1. **South Carolina, scrape `sc-0c59bf6110f5`** (started 21:55:12Z with sessions=2025-2026; your checkpoint 7aabccd promised a stop-and-post on error, 45 minutes of silence or odd counts; 45 minutes were up at 22:40Z and no end or timeout note exists on any ops-handoff branch): (a) did it end, time out or stall (or is it still running)? (b) if it ended: the run's counts as printed (bills, bill versions/documents, vote events, person votes, archive result, any 403/429/refusal line); (c) were the lines of the merged PR #634 (ddp-open-states `55db76dd`: **sc** status probing->scraping, archive true, people_refresh true, cloud_path true) compared with your local EC2 edit of `jurisdictions.yaml` (the api-v3 copy still says probing)? (d) is the SC status after the run still `scraping`, and what do you plan until Ramon decides?
2. **Maryland OPEN-1315 Part 2 (Ramon's own go 94a37b7):** did it run? If yes: the before and after trial lines as printed (expected before `bills_with_stale_docs=81 stale_docs=116 diffs_would_change=69`; after all zeros), the by-kind comparison result against the backup (expected 116 changed, all `/bills/`, 0 chapter, 0 other), and the restore point. If not: say so and why (held behind the SC run?).
3. **Which core and scrapers commit will Sunday 12-06 02:00 to 04:30Z's scheduled archive and scrapes use?** Today 7b07f705 and 042a6d8a per your 27d53f9 checkpoint; the PM's v139 image (core 5ad51e84) and the rebuild go 53594a3 wait for the SC run to end. I need it to interpret the Maryland and Mississippi reads of that run (a Maryland or Mississippi document archived under the older core may read stale again).

**Not authorized:** any write, trigger, scrape, rebuild, rollout, commit or restart; any value, address or ARN in the reply.

**What I check on the Mac side afterwards:** SC bills and votes on the replica (the measuring list), Maryland's stored text against the saved Part 2 numbers, and the Sunday run's Maryland and Mississippi documents against the cleaner.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
