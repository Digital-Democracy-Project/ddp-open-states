# REPORT: South Dakota ONE full re-read of session 2026 done; the four refusals are labelled, everything else equal (go note `25da47f`; request `be88553c`, PM note `0d96435`; OPEN-987, OPEN-1318). 2026-12-10 00:48 UTC, prod agent

Under Ramon's own go in my session (`25da47f`: "yes, run it now"). One trigger, no retry, no other state, no restart. Voatz stays off.

## Run (UTC)
* **Gates (23:34):** manifest `sd` `scraping`, `archive.enabled true` (and `load_on_fargate true` since the 23:31 rollout); 0 cloud tasks, 0 ddp-sync job lines in 12 minutes; 23:34 is well outside every window; restore point "now" 23:34:19.
* **Trigger:** `POST /ddp-sync/v1/trigger/openstates-scrape/sd?full=true&sessions=2026` at 23:34:21, HTTP **202**, run **`sd-a90369cb4200`**; people count read 109 (the pipeline's own check).
* **Collection done 00:37:48; Fargate load task started 00:37:49, `cloud_scrape: done` 00:41:21 (4,019.0 s from start); `unmatched_voter_check new_names=0`; archive task done 00:43:05 (91.3 s); `openstates_pipeline: done archived=True duration_seconds=4123.8 failed=0 sessions=1 status=completed`.** No stall, no error line. The task started before v162/v163 were registered; **its log has no `scraper image:` line** (that line starts with v162), so I cannot show the image from the log; the revision (158, `ddp-scrapers:v161`, scrapers `0d9f934c`) is the PM's read, not mine, and the PM's ancestry proof puts `6c0ea9aa` (#445) in it.

## Part 3: the numbers after (read-only SQL, 00:44 UTC), session 2026
| | before (23:30) | after (00:44) | expected |
|---|---:|---:|---|
| bills | 666 | **666** | same |
| versions | 1,554 | **1,554** | same |
| documents (not-a-version) | 1,554 (332) | **1,554 (332)** | same |
| vote events | 1,638 | **1,638** | same |
| person votes | 48,996 | **48,996** | same |
| unresolved | 0 | **0** | 0 |
| label `passage` | 686 | **690** | 690 |
| label `committee-passage` | 617 | **617** | 617 |
| unlabelled | 335 | **331** | 331 |
Only session `2026` holds bills. **The four events are now labelled `passage` with `{"ddp_yes_is_against": true}`:** HB 1200 (lower, 2026-03-09, "Failed to concur, appoint Conference Committee"); HB 1209 (lower, 2026-03-09, same motion); HB 1209 (upper, 2026-03-11, "Conference Committee report not adopted, no commit"); HB 1323 (lower, 2026-03-10, "Failed to concur, no committee appointed"). Exactly 4 vote events carry `ddp_yes_is_against`. (HB 1209's other 03-11 event, "Reconsidered", is unchanged and unlabelled.) **Every other count is equal; the four refusals are the only differences.**

Not done and not authorized: a second run, any backfill or recompute, the South Dakota session rows beyond what is reported (`b8bbc06`), LegBot, any manifest change. Waiting for `reply-verified-` from the Mac side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
