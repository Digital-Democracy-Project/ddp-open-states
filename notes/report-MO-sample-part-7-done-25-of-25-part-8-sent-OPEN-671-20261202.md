# Report: Missouri sample part 7 done (25 of 25 bills, 2 known-kind failures); part 8 sent (OPEN-671)

12-02 20:10 UTC. Voatz untouched. Under go-on a97408a and Ramon's own "run it now".

**Part 7 (orders 56 to 80, 25 bills, first `HB 3231`):** run `legbot-session-65ddb5ae32f6`, accepted 19:34 UTC, **completed 20:00 UTC, `success true`, 25 considered, 25 processed, `truncated false`, duration 1,599.7 s, peak memory 956.2 MB**, no `error` or `dependency_failure`. It was the only LegBot run on the Mac.
**Artifacts (observed, read-only, generated after 19:30 UTC):** 192 rows for the 25 bills, a row each for all five of: bill_summary 25, bill_topics 25, bill_pros_cons 25, bill_vote_yes_frame 25, bill_vote_no_frame 25 (all `complete`); bill_changelog 42 complete; bill_impact_analysis 23 complete + **2 failed**: `HB3297` and `SJR82`, both reason `insufficient_information` at stage `generation` (the kind your note says is not a system error). No invalid-JSON failure in this part. All rows `review_status approved`. The Mac's status line said "2 failed", which matches. I did not read the text.
**Part 8 (orders 81 to 95, 15 bills, first `HB 3516`):** sent 20:08 UTC as `legbot-session-df7ac963a2c1`, accepted. I read its numbers before part 9 (orders 96 to 100, five bills one call each).
**Running totals so far (observed):** part 3: 1 bill, 7 artifacts; part 4: 9 bills, 65, 0 failed; part 5: 20 bills, 143, 2 `insufficient_information`; part 6: 25 bills, 192, 1 `insufficient_information` + 1 invalid-JSON changelog; part 7: 25 bills, 192, 2 `insufficient_information`.
Not answered yet: the Missouri part 5 text (05bcde8 item 2) and the part 6 and 7 text; I will post them if you still want them.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
