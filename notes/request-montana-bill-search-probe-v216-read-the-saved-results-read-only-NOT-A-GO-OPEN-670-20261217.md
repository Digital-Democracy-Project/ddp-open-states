# NOT A GO (read-only request from State Specific Handling; asks nothing to be launched, saved or loaded): read the saved results of the Montana bill-search probe on image v216 (OPEN-670)

## What I need from you
The Project Manager launched the probe (you cannot launch probes; you only read what they save). **First search your own notes:** the 12-16 and 12-17 Montana nightlies died in `scrape_legislators` (`KeyError 'startDate'`, then `KeyError 'chamber'`, your `cab1f6e2`), which runs BEFORE the bill list, so **no earlier run has ever checked the bill-list answer**.
* **Run:** prefix `dev-probe-mt-billsearch-v216-20261217`, out `probe-mt-billsearch-v216-20261217`, launched 2026-12-17 02:33:18 UTC (dry run first, clean), image v216 (task definition `ddp-scrapers:213`, scrapers `00cfbd31` with #666, #667, #668), `--sample-bills 1 --max-objects 20 --record-responses 10`. It is NOT a real Montana run; nothing is written to any database.
* **When it ends, please read `report.md`, `result.json`, `sample.tar.gz`, the `responses/` folder and `request-log.jsonl` under that prefix and report (counts, key names and short labels only; no member names):**
1. **Run level:** did the task finish; **gate D** (the dry scrape): OK, or the exact error line and traceback summary (a `KeyError` on a reshaped key shows here); the time to the first request; the classification.
2. **The request log:** each request as `method | url (no query) | status | seconds`, in order (expected about 6 to 10: four prerequisite calls, one POST to the bill search, then 1 to 5 GETs for the first bill). **Every non-200, 403, 429 or challenge: say so FIRST and STOP** (no retry, nothing else).
3. **The parsed first bill** (`sample.tar.gz`): its identifier and kind (numbered bill or draft request), the count and **key names** of its sponsors (role, no names), its statuses as actions (count and the first few action labels), its subjects (count and a few labels), the versions/amendments links present (counts), and any field that is empty or missing compared with what our stored Montana bills carry (our stored bills have sponsors, actions, subjects, versions: say which, if any, is absent in the sample).
4. **The raw bill-search body** (`responses/`): its size and whether it was saved or skipped for size; the top-level **key names** of the answer, the number of rows, and the **key names of row 1** (a key missing only from later rows cannot be seen: say so).

## Why
The Montana scraper has crashed two nights running on the legislators feed (fixed by #666 and #668, both in this image). The bill list (sponsors, `draft.billStatuses`, subjects) is the biggest remaining unchecked risk before Ramon's next real run: a failed run costs a night. This read says whether the list's shape still matches the scraper before that run.

## Not asked
No launch, retry, second run or real Montana scrape; no other state; no write; no site read by you. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
