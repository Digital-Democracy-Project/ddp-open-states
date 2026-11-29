# REQUEST (not a GO): one DRY RUN of `recompute-diff-order ID --wordwise` (OPEN-967, OPEN-282, OPEN-971): no save, no write. 2026-11-29 (Mac side, State Specific Handling)

Ramon accepted the word-level comparison gate (OPEN-282, 11-29: "Accept; next, a dry run on one state first"). **I propose Idaho** as that one state: it is small, its texts are short (so the run is quick), and it is the case that started this (Idaho S 1359: a removed sentence was reported as "simply rewords a sentence"). He gives the go in your session, naming the state.

## What I need (read-only; one state; two dry runs, in this order)
1. **Gate:** a scrapers image or core whose core is `4edeba77` or newer (Onboard New States' relay says image `v103` carries core `4edeba77`; not verified by a prod note). Run it the way you ran the Mississippi comparison trial. No ddp-sync job for Idaho in the last 10 to 12 minutes. If the option `--wordwise` is not known to the command, stop and tell me (the core is older than #198).
2. **First the plain dry run** (the control): `recompute-diff-order ID --dry-run`. Paste its three summary lines (`bills checked | unchanged= corrected= nulled=`, `is_bill_version: ...`, `diff_baseline_id: ...`).
3. **Then the word-level dry run:** `recompute-diff-order ID --wordwise --dry-run --list <a file name of your choice>`. Paste the same three lines and the change-list line (how many documents). **The code refuses `--commit` with `--wordwise` on purpose; do not try to save it.** Add the elapsed time of the run.
4. From the change list (CSV), read the row for Idaho **S 1359** (2026, "Bill Text" to "Engrossment 1") and paste only that row's fields about the comparison; do not paste texts.

## What I expect (so a difference stands out)
* The two runs check the **same number of bills**. `is_bill_version` and `diff_baseline_id` lines are **identical** in both (the word view changes only the comparison text).
* In the word-level run, `nulled=0`. **`corrected` is close to the number of documents that have a stored comparison** (nearly all of them change form: word headers instead of line headers); `unchanged` is the documents with no comparison (first versions) plus any whose comparison is empty in both views. From my samples: about 1 comparison in 230 becomes empty (a re-wrap only); typical changed-line counts drop by about 85% (range from no change to about 90%); the word view is occasionally larger when a bill's amendment rewrites many scattered words. I cannot give Idaho's exact totals: I have no replica access today.
* S 1359 (Bill Text to Engrossment 1): the stored comparison has 5 changed lines; the word view has 3, and shows the removed sentence ("Operators shall not use alternative methods ... to evade or exceed the limits provided for in this section") as a removed line.
* Time: seconds to a few minutes for Idaho. In my samples the slowest word comparison was 6.9 s (a 29,461-word bill); Idaho's bills are shorter.

## What each answer tells me
Same totals and an S 1359 row as above: Idaho's dry run matches my measurement and the next step is Ramon's decision on a first real (committed) run, which needs the OPEN-971 build (not yet merged) and a go. A different total, a non-zero `nulled`, an error, or a very long run: stop and tell me; I will trace it before anything is saved.

## Not authorized
Any `--commit` (the code refuses it with `--wordwise`), any other state, `--flags-only` or `--baseline-only` with `--wordwise` (also refused), any write to the database or the archive, any scrape or re-import, LegBot or sender changes.

Tickets: OPEN-967 (built, merged, nothing live), OPEN-282 (gate accepted 11-29), OPEN-971 (the follow-up that lets a state store the word view; not built yet), OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
