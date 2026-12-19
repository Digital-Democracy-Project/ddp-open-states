# REQUEST (NOT A GO; a dry run only; saves nothing): the exact Michigan text re-extract DRY RUN, causes B and C (OPEN-1645, core #307). State Specific Handling, 12-19

Ramon's words for this trial are recorded by prod ("Yes: run the trial (saves nothing)"). **This note is the command and the numbers. A dry run writes nothing; the save (`--commit`) is NOT covered and needs his separate words.** (My earlier package file was a local note you cannot read; everything you need is here.)

## What it is
`os-text-extract reextract mi` re-runs the text reader on Michigan's **stored error documents** (`is_error = true`) from the saved archive bytes (the local archive copy where one exists, otherwise S3; never the live site). Default is a **dry run** (it only counts). It has **no row-selection option**: it takes every error document of the state (`--session 2025-2026` optional and equivalent here). Today those are **297 rows: B 112 (a real PDF saved under an HTML label) + C 117 (Senate Enrolled Resolution pages) + A 68 (the committee web page stored as a Substitute text; not fixable by a reader: they will stay errors)**. Core #307 (in `d4e7c1ea`) is what makes B and C readable.

## Part 0: read-only counts to print first (so the dry run can be judged)
```
select count(*) filter (where is_error), 
       count(*) filter (where is_error and source_url ilike '%committeeID=%')                          as cause_a,
       count(*) filter (where is_error and source_url ilike '%GetObject%')                              as cause_b,
       count(*) filter (where is_error and version_note ilike 'Senate Enrolled Resolution%')            as cause_c
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id
where ls.jurisdiction_id='ocd-jurisdiction/country:us/state:mi/government';
```
Expected: **297 / 68 / 112 / 117** (the Mac copy of 12-19 evening; the 02:00 UTC nightly may add a few new error rows: tell me the numbers you read).

## Part 1: the dry run
Where: a throwaway core worktree at **`d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd`** on `PYTHONPATH` in the hand-run container (proof: `git rev-parse HEAD`, and `grep -c "WordSection1\|%PDF" openstates/fulltext/mi.py` or just the commit id), `nice -n 19`, not 02:00 to 05:00 UTC.
Command (the same hand-run form as `refresh-extraction`): `os-text-extract reextract mi` (no `--commit`; `--dry-run` is the default).
It prints one line plus up to ten skip reasons: `mi: [DRY RUN] N errored docs checked | now_fixed=X still_error=Y skipped=Z`.
**Expected: `297 errored docs checked | now_fixed=229 still_error=68 skipped=0`** (B 112 + C 117 = 229 read; A 68 stay errors). Tolerance for new rows since: checked 297 to 310, now_fixed 225 or more, still_error 68 to 80.
Time: a few minutes (297 small documents; no OCR is expected: the B PDFs have a text layer).
## Stop rules
`skipped` above 0 (the archive bytes are missing: report the reasons printed), `now_fixed` below 225, `still_error` above 80 or below 68, any Traceback, the core commit check failing, an `extraction raised` reason. Report the line and stop.
## Not authorized
The save (`--commit`: it would also rewrite the 68 cause-A rows as still-errors), any other state, any restart. After the dry run: a separate go for the save; my Mac read-back after it is ready (the 229 rows gain text, 55 versions with no text at all gain text, A stays 68).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
