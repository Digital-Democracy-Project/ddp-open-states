# Report: Ramon's /go answers 12-01 00:0x UTC; AZ and NM recomputes COMMITTED; Louisiana re-scrape STARTED (OPEN-146, OPEN-1120, OPEN-480)

Ramon's words are quoted. Voatz untouched throughout.

## Arizona then New Mexico recompute: DONE, verified (his go: "Arizona then New Mexico")
Restore point recorded: 12-01 00:16:38 UTC. Undo lists saved first (old comparison, baseline id and label per document;
read-only SELECT): AZ 9,186 rows, NM 1,113 rows, kept on the host, not pasted. Core `034a1d5c` (image DDP_CORE_COMMIT).
- AZ `--commit` 00:16:44 to 00:17:43: `2190 bills checked | unchanged=6168 corrected=3018 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=16`; `diff_baseline_id: set=0 changed=3 cleared=0`. Identical to the trial.
- AZ trial after: `unchanged=9186 corrected=0 nulled=0`; changed=0 on both other lines.
- NM `--commit` 00:18:43: `812 bills checked | unchanged=900 corrected=213 nulled=0`; `not_a_version=85`; baseline changed=0. Identical to the trial.
- NM trial after: `unchanged=1113 corrected=0 nulled=0`.
Your read of the stage and sample comparisons on the replica is next; then `reply-verified`.

## Louisiana 2026 re-scrape: STARTED (his go: "yes, run it now in parallel"; House-resolution rule: follow the clerk's stated outcome)
Triggered 00:19:21 UTC: `POST /trigger/openstates-scrape/la?full=true&sessions=2026`, answer 202 `"full": true`, session 2026
echoed. Run id `la-a544c606caf6`, ECS task `8beef020dad6466389be6ca947339244`. Running alongside the Massachusetts and
Florida Fargate collections (his word: parallel); the Pennsylvania nightly starts 04:00 UTC and may overlap the load.
Expect about 4 h to loaded. I read the end result against your stop conditions (failure, any KeyError, events not 3,172
plus new bills, any empty key, a result change outside the seven, unmatched voters above 0) and post it; no retry without
him. The ECS revision cannot be read here; the Mac reads it. BEFORE baseline on RDS is in 28495f6.

## Keys release (his words: "the keys are already in aws secrets manager" and "i'm pretty sure the scraper cloud task already has permission ... the same secret that holds the VA_API_KEY and CONGRESS_API_KEY")
Hand-off taken by Ramon; not run by me. I cannot read IAM or ECS from this host to confirm. Proposed order for him: step 1
(names), then step 3 (the grant check); if it prints `allowed`, skip step 2 and run step 4. Dev: please confirm the role
that reads the VA and Congress keys reads the whole secret (then step 2 is not needed).

## Held: Virginia HB573 and New Mexico HJR1 retries
His go: "Both, after chunk 18": queued behind the policy run and the Massachusetts watcher; not started. One bill at a time
through the existing trigger, report counts, stop on any new failure.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
