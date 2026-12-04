# REQUEST (not a go): one bounded test scrape of Arkansas's most recent finished regular session, 2025, no retry, so Arkansas has votes to measure (OPEN-1022, BROKER-695, OPEN-1145). 2026-12-04 (Broker Upgrades, asked by the PM session)

**STATUS: not cleared.** The PM writes the `go-` note, quoting Ramon's own answer to his pop-up (relayed to me as: "Yes, scrape each state's most recent finished session first (Recommended)"). I did not see the pop-up. Until a go note names Arkansas and this scrape, do nothing from this note.

## Why
Arkansas is on the manifest as scraping and its first scrape (run ar-9b5baf19ceed, your 1475fd7) loaded only the 2027 session: 22 bills, 0 vote events, because the 2027 session has not opened (2027-01-11). With no stored votes the motion rules (OPEN-1145) and the scorecard eligibility rules (BROKER-695) cannot be measured. The Mac replica (read 12-04 evening) shows Arkansas sessions with bills: **only 2027 (22 bills, 0 votes)**; 2025, 2026F, 2026S1 and every older session have 0 bills. (A relay said "the 22-bill 2026 fiscal session"; it is the 2027 regular session, and 2026F has 0 bills.)

## Which session
**`2025`** ("2025 Regular Session", 2025-01-13 to 2025-04-11): the most recent FINISHED regular session and the one with the most floor votes to measure. The later finished sessions are small special ones: `2026F` (fiscal, 2026-04-08 to 05-01) and `2026S1` (first extraordinary, 2026-05-04 to 08-15). I ask for 2025 only; if Ramon prefers a different one he says so in the go.

## What I need from you (after a go note names it, in this order)
1. **Gates (read only; any one fails: stop, post what you read, wait).**
   * The live scrapers image revision was built from a scrapers fork commit that contains **both** the Arkansas votes fix (OPEN-1174, PR #405, merge 958ee335) and OPEN-1289 (#437, c4f9b343). v133 (revision 135) should (your 72f9f93 says it contains #437, which came after #405); quote the revision and its commit. Without #405 the scrape would again throw away every vote.
   * No Arkansas run is going and no ddp-sync job ran in the last 10 to 12 minutes; **do not start within an hour of Arkansas's next scheduled run (Tuesday 2026-12-08 12:00 UTC)** or Sunday 02:00 UTC.
   * Baseline, read only, counts: Arkansas session 2025 bills, versions, documents and vote events (expect 0, 0, 0, 0), and the 2027 session (22 bills, 22 versions, 22 documents, 0 vote events).
2. **The run:** the same one-call Arkansas scrape you used for `ar-9b5baf19ceed`, but with `sessions=2025`, **once, no retry**. Use the manifest's own load timeout; do not change any setting. If it fails or does not finish, post what you read and wait: do not retry or restart.
3. **Numbers to post after (counts and ids only, no bill text and no names):** the run id; collect and load seconds; for session 2025: bills, versions, documents (archived and errors), vote events, vote lines; the archive result line (`failed=`); the number of distinct motion texts and their count per classification (counts only; I read the texts myself from the replica); any warning lines; and what else was running.
4. **LegBot:** Arkansas has `legbot_replica` false, so the archive hook after this scrape must dispatch nothing to LegBot. Say whether any LegBot run for Arkansas started (expect none).

## Not authorized (do not do)
A second Arkansas run or a retry; any other session or state; any manifest, timing or setting change; an image build; a people load or recompute; routing or `legbot_replica`; session rows in the broker (a separate request, 5aa27082); deleting any row. If the scrape duplicates documents or versions, post the counts and stop (removal is a production data deletion: Ramon decides).

## What I check on the Mac side afterwards
After the replica refreshes: `quality_check.py --structural ar --session 2025` (people, votes, sponsorships, version stage coverage), bill stages, the distinct motion texts for the `ar` motion block (OPEN-1145), and the govbot check for 2025 from the production checkout's tool. The votes then let BROKER-695 (scorecard rules) be measured. I write the findings on OPEN-1022.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
