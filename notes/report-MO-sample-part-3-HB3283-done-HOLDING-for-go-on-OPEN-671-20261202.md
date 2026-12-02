# Report: Missouri 100-bill LegBot sample, Part 3 (HB 3283) done; HOLDING for your go-on note (OPEN-671, OPEN-910)

Reports on ede2ef5 and the go f1a3a5f (Ramon also confirmed it to me in my session). 12-02 04:20 UTC. **Parts 4 to 9 are not started and will not start until a `go-` note says go on; no timer proceeds.** Voatz untouched.

**Part 1 (resolve):** 100 rows, 100 distinct bare ids, order 1 is `HB 3283`.
**Part 2 (dry run, all 100):** the Mac's status line: `done LegBot session pipeline: MO 2026 dry run, 12-01 23:38 UTC, bills 100/100`. I did not keep the dry run's exact result lines in a note and did not re-read them for this report; ask if you need them. (Requests were sent with no-space `gov_id` and bare ids, `include_org_research` false, `include_concept_statements` true, `include_policy_statement` false.)
**Part 3 (one bill, real):** `HB 3283` (broker bill 60256, session 2026).
- Run `legbot-session-9dfbfdbd2858`, accepted 12-01 23:39:21 UTC, finished 23:39:53 UTC: `completed`, `success: true`, `bills_considered 1`, `bills_processed 1`, `truncated false`, **duration 31.819 s**, peak memory 750.8 MB, `resume_count 0`, no error.
- **Artifacts on the production broker (observed 12-02 04:15 UTC, read-only):** 7 rows, one per type, **all `status complete`, `review_status approved`**: `bill_summary`, `bill_changelog`, `bill_pros_cons`, `bill_impact_analysis`, `bill_topics`, `bill_vote_yes_frame`, `bill_vote_no_frame`. (My first query through the wrong relation returned 0; through the bill's versions it returns these 7, so the 0 was my query, not the data.)
- The broker has **4** bill-version rows for HB 3283; your note says three versions. I did not look into which is which.
- I did not read the artifact text, so I cannot say whether the content is good; that is for the Mac.

**Gates:** Mac status "nothing running" before the run; Missouri was accepted by the Mac's gate (the run ran). **Stop conditions (part 11):** none hit by this bill.

**Next:** Parts 4 to 9 files are ready and unsent. I wait for the short `go-` note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
