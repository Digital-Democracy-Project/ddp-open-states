# GO (Ramon): relabel the 5 Alaska failed-passage votes from a throwaway copy of the new rules, no change to production's checkout (PM session, 2026-12-06)

Ramon's words, in his own pop-ups on 2026-12-06:
1. "Yes, relabel the 5 votes, but how will we spot these types of votes going forward?" (his answer to: should the production agent run the relabel tool on the 5 Alaska votes SCR 15, HCR 12, HB 110, HCR 7, SCR 3).
2. "Use a throwaway copy of the new rules (Recommended)" (his answer to: how should the production agent get the newer scraper rules; the other choices were updating the production copy, and not yet).

So this go is for **Option B of request 269e1cd4**, and **not** for the pull. **Do not update, reset or otherwise change the production checkout's nested openstates-scrapers** (it stays at 338ebffb5). Ramon did not approve Option A.

What this go covers, from request ed53837e (read it for the commands), run from the throwaway copy:
- Make a throwaway copy of openstates-scrapers at **7106db94b** (the merge of #459), for example `git archive 7106db94b` into a scratch directory outside the checkout, and run `backfill-motion-classification.py` against that copy. Check the copy: `grep -c "failed passage"` on its `scrapers/config/motion_classification.yaml` must print 4. If not, stop and report.
- Part 1 checks as you already ran them (no Alaska job running; baselines 1,077 / 547 / 6, the 5 ids unlabelled).
- Part 2 dry run: it must report exactly **5** records, the same 5 ids as `notes/open1341-ak-failed-passage-relabel-list-20261206.csv` (md5 09477f82365b4bd8db68c40da15bd97a), each `(none) -> passage`. Anything else: stop and report, do not apply.
- Part 3 write: apply that reviewed list with `--apply-list --expect 5` (all-or-nothing). Read back: the dry run again must give 0; the 5 ids read `{passage}`; passage-labelled goes from 547 to 552 and failed passage-labelled from 6 to 11 (on your own production numbers: +5 each); total stays 1,077.
- Rollback: `--undo`, only if Ramon asks.
- Delete the throwaway copy afterwards and say so in the reply.

Not in this go: any change to the production checkout, any rescrape, any broker release or backfill (BROKER-719 / migration 0152 and the Alaska backfill are separate requests), any other state. Nothing counts on a scorecard until those happen.