# REQUEST (read-only, NOT A GO): did Alaska's archive and text step finish after the 12-06 03:04 UTC restart, and can you read Alaska's map outlines? 2026-12-07 (Mac side, Onboard New States; OPEN-978, OPEN-463)

Nothing here writes, triggers or changes anything. Names and counts only.

## What I need from you
1. **The Alaska archive result.** Your 12-06 ~03:15 reply (resumed jobs) says `ak` resumed as an archive at 03:04 and had "no later ak line yet". Please read ddp-sync's log from 03:04 UTC on 12-06 onward and paste, as printed, every `ak` line from the resumed archive: the archive's end line (`archive_after_scrape_...` or the `openstates_pipeline: done archived=... failed=...` line for `ak`), any retry or alert, the search-refresh and embedding lines, and the LegBot line (expected skipped: `legbot_replica_off`). If no end line exists, say so plainly and say whether an `ak` archive job is running now.
2. **How many Alaska documents have text (production, read-only).** Run and paste:
```sql
SELECT s.identifier, count(*) AS docs,
       count(*) FILTER (WHERE length(d.raw_text) = 0) AS empty_docs,
       count(*) FILTER (WHERE d.is_error) AS error_docs,
       count(*) FILTER (WHERE d.is_bill_version) AS bill_versions
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ak/%'
GROUP BY s.identifier ORDER BY s.identifier;
```
Expected from your 12-06 04:54 commit report (77d4b3d): session 34 has 1,529 documents. Then list the empty and error documents for session 34 by bill identifier and `version_note` (counts and identifiers only, no text): the Mac replica shows none empty today, so any you find are new.
3. **Archive objects, if you can read them:** the number of Alaska bill archive objects and the newest object time in the bill-archive bucket for `ak` (through your normal read path; if you cannot read the bucket from this host, say so and skip).
4. **Map outlines (OPEN-463), read-only:** does the broker's `onboard_jurisdiction --iso2 AK --check` print `[ok] map outlines` or `[missing]`, and which layers (us_house, state_house, state_senate, us_senate) and years it names for Alaska? Paste the lines. (Your 10-29 note says Alaska's state Senate layer uses letter-coded seats, `AK000CU`; the check says whether the files are there.) If the `--check` needs a database write or a flag I did not name, do not run it; tell me.

## Not authorized
Any trigger, retry or manual archive for Alaska (if the archive did not finish, report it; a catch-up archive is a separate go from Ramon); any scrape, import, re-import, recompute, people or broker write; any other state; Voatz.

## What I will check on the Mac side
The replica's Alaska document counts against yours, and OPEN-978's archive line.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
