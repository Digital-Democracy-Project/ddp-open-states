# REQUEST, READ-ONLY, NOT A GO (a listing and a log search; nothing run, nothing written): is Massachusetts's catch-up record kept between runs? (follow-up to your read of run `ma-a763fb7637e2`)
## What I need from you
1. **List the `_cache/` folders of the scraper-memory bucket for Massachusetts and Mississippi:** the keys under `prod/ma/_cache/` and `prod/ms/_cache/` with their LastModified. **Expected: `prod/ma/_cache/ma_catchup_194.json`** (and `ms_catchup_<session>.json` for Mississippi). Note: the `ma_194th.count` / `ma_194th.ts` files you found are the run markers one level up (`prod/ma/`); the catch-up record is saved in the `_cache/` folder, after a successful whole run, last of all.
2. **Search the task log of `ma-a763fb7637e2`** for the lines `OPEN-609`: either "catch-up run reads N of M bills" (the record was found and used) or "reads every bill" / "the last full walk was on ..." (no record or a full walk), and for **`could not save ma's catch-up record`** (a failed save). Report the lines (counts and words only).
3. **Say plainly what you found and that you wrote nothing.**
## What this means (for your reading, not a task)
Nothing is asked of Ramon. By the code, the record is persisted to S3 and the next run reads it back, so the retry set of the Massachusetts cosponsor fix (#670) is NOT lost on Fargate. **If there is no `prod/ma/_cache/ma_catchup_194.json` after a SUCCESSFUL whole Massachusetts run, that is a real persistence bug: report it and I will look.** The check that matters most is **Monday's run (12-21 12:00 UTC) on revision 214, which carries #670 (image v217)**: after it ends, the listing in (1) should show the file with that run's time.
## Not authorized
Any scrape, trigger, write, delete or setting change.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
