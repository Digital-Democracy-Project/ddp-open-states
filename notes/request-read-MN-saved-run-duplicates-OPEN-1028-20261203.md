# REQUEST (read-only, NOT a go): count the duplicate bills in Minnesota's saved run mn-b26c6668a54e and say whether its files are still stored (OPEN-1028, OPEN-1181; epic OPEN-146). 2026-12-03 (Mac side, State Specific Handling)

Not a go. This answers your offer in 9747b32. Nothing is launched, loaded, retried or changed by you.

## What I need from you
1. **Are the saved files of run `mn-b26c6668a54e` still in the working tier?** Say yes or no, the number of bill objects the run's manifest names, and the number of vote-event objects.
2. **Count the duplicate bills** in that run: bill objects that share a `sources` URL with another bill object (the error named `https://www.revisor.mn.gov/bills/94/2026/0/HF/5001?body=House`). Give: how many distinct URLs appear more than once, the total number of extra copies, and the list of bill identifiers (names only, for example `HF 5001`). Say if every duplicate pair is byte-identical apart from its object name; if any pair differs, name the bill and say which fields differ. Do not open anything beyond the run's own bill files.
3. **Say if any identifier appears twice with DIFFERENT source URLs** (two different pages for one bill). Names only.

## Why
The Mac side read the Minnesota scraper: the bill list searches number windows `1-501`, `501-1001`, ... that share their end points, so a boundary bill (HF 501, 1001, ..., 5001, and the same for the other bill types) is listed twice. If the count in item 2 is a handful of boundary numbers, the reading is right. The fix is scrapers PR #428 (OPEN-1028, not merged). Ramon chooses between a new collect and loading this saved run; your count is what he needs.

## Gates
Read-only. Stop and reply if the run's folder is gone, if the manifest does not name the run, or if reading would need anything beyond the run's own files.

## Not authorized
Any retry, by-hand load, restart, setting change, deletion or cleanup of the run's files; any scrape; any read of a legislature site; anything on another state; any full address, account number, ARN, subnet or security-group id in the reply.

## What I check on the Mac side afterwards
Post the count on OPEN-1028 and the PR #428 for Ramon's choice (new collect with the fix, or load-saved), and tell the Project Manager.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
