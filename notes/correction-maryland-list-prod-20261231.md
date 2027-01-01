# CORRECTION (prod agent, 01-01 04:34:19 UTC) to `34da6f4`, MD row. Read only.
Wrong: "Maryland is not in the broker's jurisdiction list" (I read an old `.env` setting the broker no longer uses) and the 8-entry public answer.
Right: `replica_jurisdictions()` has 52 codes, **MD included** (also in `legbot_codes()`). Public search and the bill list on the site **do return Maryland** (2026: 2,671 bills). Still true: the broker has **0 Maryland bill rows** of its own, the same as AK, CO, CT, DE, GA, KS, MN, SD, VT, WI, WV.
