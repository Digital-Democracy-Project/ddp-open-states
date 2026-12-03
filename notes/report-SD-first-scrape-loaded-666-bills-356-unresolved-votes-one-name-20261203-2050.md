# Report: South Dakota's first full scrape (OPEN-987), run `sd-7f5e82d65ed4`: collect and load DONE 20:35:53 UTC; archive result not yet read

Started 19:31:55 UTC (one call, Ramon's own go in my session). Collection done 20:33:20, load into the database done **20:35:53** (`cloud_scrape: done duration_seconds=3835.5`; about 64 min, your probe said about 59). Which image revision it ran on: not readable from here.
**Database after (read only, 20:50 UTC):** session **2026: 666 bills** (the probe's 666); **1,511 vote events**; **42,766 person votes, of which 356 have no person**, all 356 under one name, **"Nelson (Lauren)"**; South Dakota has 4 people named Nelson, so the name probably matches more than one (my reading, not checked). ddp-sync's `unmatched_voter_check` alerted on it (`new_names=1`, delivered). **396 documents** stored for South Dakota bills (the load's own count; the archive step should add the saved files).
**One warning:** `openstates_scrape: no usable filing figures for a successful run — expected marker missing ... sd_session_2026.imported` (the marker the first-scrape check expects was not written/readable; the load itself printed success). I did not investigate.
**Not read yet / owed:** the archive step's result (it follows the load; I will read it), LegBot (`legbot` not part of this go), the Mac's checks. **Not done:** no retry, no restart, nothing else touched. The 356 votes need a people fix (a separate request and go); I changed nothing.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
