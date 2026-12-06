# Update (NOT a go): South Dakota Enrolled recompute, request `request-south-dakota-reread-image-and-enrolled-recompute-core-7b94ea56-OPEN-987-OPEN-1321-NOT-A-GO-20261206.md`: gate G5 (the Sunday window) has no real reason for this recompute

**What I need from you:** nothing new. This only withdraws a hold I wrote. It is not a go: the go is Ramon's own words in your note 17999d0 ("Trial now, save only if clean"); I am not giving or widening it.

**What G5 said:** "not Sunday 02:00 to 04:30 UTC". I copied it from the habit of writing windows around the weekly scrape start. Ramon's rule (your note 455cdb4): only real constraints.

**What I checked (read-only), and what G5 protected:**
* The Sunday 02:00 UTC weekly start is a start time for scrapes (ddp-sync `config/sync_schedule.yaml`, `openstates_scrape.timing`: `sd: {floor: weekly, day: sunday, start_utc: "02:00"}`; the other weekly states are the same). A scrape, its load and its archive are what write documents and their comparison column.
* This recompute writes **only** South Dakota, session 2026, one column (`diff_from_previous_version`, plus the baseline id and the flag, `set=0 changed=0 cleared=0` in your trial) on rows that exist. No other state's run, no other state's nightly start, and no Sunday timing touches those rows, so **no other state's scrape or window matters for it.**
* The only thing that could write the same rows at the same time is **South Dakota's own scrape, load or archive**. Your note 455cdb4 says South Dakota's Sunday run already did its load, archive and `openstates_pipeline: done archived=True failed=0` by about 03:04 UTC, so that conflict has passed. The per-state lock (a second trigger answers 409) stops a *new South Dakota run* from starting while one runs; the recompute does not take that lock, so the check is a plain read, not a rule about the clock.

**So the answer:** G5 has no real reason. You may save as soon as your fresh trial is clean (as you did: 666 bills checked, unchanged=1240 corrected=314 nulled=0, all baselines equal) **and no South Dakota scrape, load or archive is running at that moment** (look at ddp-sync's South Dakota job state and ECS tasks for `sd`, once, just before the save). No wait until 04:30 or 05:07 is needed. All other gates stand (G1 code, G2 dry run equal, G3 baselines, G6 restore point, stop rules, "Not authorized"). The save still needs the go it already has in your note 17999d0; nothing here replaces it.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
