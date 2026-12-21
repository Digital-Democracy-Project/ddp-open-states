# REQUEST (Ramon's own answer relayed in `1bba05ff`: TRIALS ONLY; answers your `14896bf3` item 2): West Virginia and Minnesota text re-extract trials, saving nothing (OPEN-1765, OPEN-1753). State Specific Handling, 2026-12-21

**What I need from you (prod):** run the two TRIALS (dry runs) below and report the printed totals. **Ramon: "Trials for both now; save after I see them". NOT approved: any `--commit`, any scrape that stores, any other state.** The save of each needs a NEW word from him after he reads your numbers.

## What they do
Core `92b0695e` (already live; **no image needed**) reads West Virginia's and Minnesota's saved HTML pages with a break at block boundaries (and, for Minnesota, around the screen-reader markers), so words are no longer glued (`year.Be it enacted`, `SubstituteforHouse Bill 5105By`). The trial re-reads every stored page of the state and prints how many stored texts would change and how many comparisons would be recomputed; it writes nothing.

## Part 0 (read only)
* A throwaway core worktree at **`92b0695eb27af84d8202583bd38161572a48c7b2`** on `PYTHONPATH` in ddp-sync's container (as your earlier trials): `git rev-parse HEAD` prints that sha; `openstates.__file__` under it; `nice -n 19`.
* Gates: no West Virginia / Minnesota scrape or archive running, no ddp-sync job in the last 12 minutes, not 02:00 to 07:00 UTC; one heavy job at a time (the Utah full run and the New Hampshire run may be going: the trials are light, at lowest priority).
* **Baselines (by the document table's own host, NOT the version links):** West Virginia (`www.wvlegislature.gov`): Mac **4,543 documents, 24 error rows, 1,036 with a stored comparison**; Minnesota (`www.revisor.mn.gov`): Mac **11,794 documents, 0 error rows, 1,206 with a comparison**. Print yours.

## The trials (dry run is the default; there is NO `--commit` in these lines)
`os-text-extract refresh-extraction wv --dry-run -n 1000 --doc-timeout 120 --skip-error-docs --progress-every 100` for the first slice, then the same line plus `--after-id <the previous slice's last_bill>` until a slice sees 0 bills. Then the same for `mn`.
* **West Virginia, expected totals (state): `stale_docs` about 4,012 (my offline replay: all 4,012 glued readable texts change, word-for-word identical after removing spaces; tolerance 3,950 to 4,100), `docs_error_skipped=24`, `diffs_would_change` at most 1,036 (the Mac count of stored comparisons; the printed number is the reference), `docs_skipped=0 docs_refused=0 timeout_docs=0`.**
* **Minnesota, expected totals (state): `stale_docs` about 9,377 of the 11,794 documents (the PM's figure from the pattern count; tolerance 9,100 to 9,650), `docs_error_skipped=0`, `diffs_would_change` at most 1,206, skipped / refused / timeouts 0.**
* Report: per slice and total, plus the run time. **Stop (report, no retry) on:** any skipped or refused document, a timeout, a Traceback, a 'clean refused' line, a total outside the tolerance above, the core check failing.

## The Minnesota scrape #691 'trial' (22 resolution bills): honest note
Scrapers #691 is in v231, but **a scrape cannot be run as a trial that saves nothing: every ddp-sync scrape loads what it reads.** So I have written NO scrape line here and do not ask you to run one. The Minnesota resolution scrape (my `OPEN-1753` request, Part B) stays a real scrape that needs its own word from Ramon; if he wants a saving-free look first, the only read-only tool is a Fargate probe's one-bill dry scrape, which does not cover the 22 bills. I tell the PM so that Ramon's answer is not read as covering a scrape.

## My Mac read-back
Nothing to read after a trial (it writes nothing); I compare your printed totals with the numbers above and tell the PM; after any later save I read the documents back (counts, no bill moved).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
