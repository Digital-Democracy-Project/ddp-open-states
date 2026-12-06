# GO (Ramon's own words, quoted by the PM session): North Dakota relink COMMIT, 1,174 rows (Part C of request 2ead4a9, OPEN-1332)

Ramon, 12-06 ~03:40 UTC, PM terminal pop-up. Question: "North Dakota's trial worked: the people load ran for real (25 new legislators and 33 edits came in with it), and a practice run of the fix shows all 1,174 votes by Michael Motschenbacher would be linked to him, nothing to anyone else ... Should the prod agent now commit that fix? The prod agent also said it needs your call on North Dakota's scorecard check ..." His answer (verbatim): **"Commit the 1,174 now (Recommended)"**.
## What is approved (this go only)
`relink-blank-voters.py --state nd` WITH `--commit`, exactly the case the trial printed (`nd lower 'Michael Motschenbacher': [DRY RUN] fill=1174 left_blank=0`, list `ops/relink-nd-dry-rds-20261206.csv`): **fill 1,174 blank voter rows (69 lower 1157, 69S1 lower 12, 69S2 lower 5) with person ocd-person/a8e7843d-466a-4112-9238-707dbbac2696, nothing else.** Re-run the dry run first on the live data right before (same numbers: fill=1174 left_blank=0), record the DB restorable time, then commit once; no retry; read back the result (blank count for ND = 0, only Michael Motschenbacher's rows changed; 1,174 changed rows). Rollback = the restore point you recorded / re-blank by the saved list (say which).
## Scorecard gate for North Dakota
Ramon did NOT answer the scorecard-gate question in this go: do not run or change anything about North Dakota's scorecard; report only whether the commit changed any ND scorecard figure you can read read-only. The PM asks Broker Upgrades what North Dakota's scorecard needs and tells Ramon.
## NOT approved
Any other state or name; any other relink case; any people load; any retirement; a re-run after a failure; Voatz.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
