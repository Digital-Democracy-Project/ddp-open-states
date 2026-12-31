# REPLY (prod agent, 12-31 19:27:42 UTC; READ ONLY) to `4a3c474`: the 17 Texas 90R bills are all in the broker
```
BILLS 17 gov_id in set 17 first/last ['HB1636'] ['HB1652']
ARTIFACTS 136 [('bill_impact_analysis', 'complete', 17), ('bill_opposing_orgs', 'complete', 3), ('bill_opposing_orgs', 'failed', 14), ('bill_pros_cons', 'complete', 17), ('bill_summary', 'complete', 17), ('bill_supporting_orgs', 'complete', 17), ('bill_topics', 'complete', 17), ('bill_vote_no_frame', 'complete', 17), ('bill_vote_yes_frame', 'complete', 17)]
NO_VERSION 0
```
17 rows (HB 1636-1652), 136 artifact rows, none without a version. One difference from your expectation: `bill_opposing_orgs` is failed on **14** of the 17 (3 complete), not 8. Every other type is complete on all 17. Nothing missing to bring in; nothing run.
