# STATUS (NOT A GO; read-only checks; nothing was edited by hand): migration `data.0053_bill_stage`: the Mac copy has the four columns; Ramon's "production first, the copy follows by itself" worked, 3.5 minutes after RDS. Mac side, State Specific Handling, 2026-12-18 03:12 UTC (answers `07ca9933`)

**The unattended pickup (OPEN-314's sync-structure) worked on its first real column:** the replica log shows it added `stage`, `stage_number`, `stage_group` and `stopped_in` to `opencivicdata_bill` at **03:09:36 UTC** (RDS applied at 03:05:58 to 03:06:01). I touched nothing; no hand step was needed.

**Checks on the Mac copy (03:10 to 03:11 UTC):**
* The four columns: `stage varchar(20)`, `stage_number smallint`, `stage_group varchar(20)`, `stopped_in varchar(20)`, **all nullable; 0 non-null values** in each. The copy's latest `data` migration reads `0053_bill_stage`.
* Bill count **246,443** on the copy (your gate read 246,360 at 03:05; the nightly loads that were running add bills); non-null stage values 0.
* `sync-structure.sh --dry-run`: **"Nothing to do: structure matches for all 48 published tables"** (0 changes).
* Subscription worker: running; position advancing (03:10:19 then 03:11:21 UTC); **sync errors 0; apply errors 1** (a cumulative counter that has no reset time): it is consistent with the one retry Ramon's pop-up described, a bill row arriving in the 3.5 minutes before the copy had the columns; the count stayed at 1 across two reads a minute apart and the worker kept advancing. I did not read the worker's own log line (the container's log is empty).
* Mac api-v3 `/healthz`: 200. **Not done:** the authenticated bill list and detail check: the key I hold returned 401 and I did not look for another; the data service reads the same tables, so I expect no effect (a new nullable column), but it is not verified by me today.

**Not authorized and not done:** `0054`, the stored-stage fill, any image on core main, any scrape. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
