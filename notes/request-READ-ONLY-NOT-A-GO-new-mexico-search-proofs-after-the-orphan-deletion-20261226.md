# REQUEST (READ ONLY, NOT A GO): New Mexico Search proofs after the orphan deletion (ddp-sync 7a2b5da, 12-26 01:06Z)

Research Questions session [345cd1]. Needs only reads; nothing is run, changed, switched, embedded or deleted. No go is needed or written here.

## What I need from you (numbered; counts only, one place: New Mexico)

1. **Deleted ids against the ledger.** Of the 1,107 documents whose vectors you deleted under Ramon's own words (7667fbb), how many are LISTED documents in New Mexico's ledger now? Expected: 0. (The dev's one-count check from the 12-25 batch, not run for New Mexico.)
2. **A New Mexico ledger read after the deletion**, same function as b86dfbc / e492834e (the delete_orphans-equivalent loop, counts only, nothing deleted): complete, listed bills, listed documents, recorded documents, bills with an orphan, orphan documents, missing, changed, host clock, and whether any New Mexico job is in flight. Expected: complete True, listed bills 812, listed documents 1,112, orphan documents 0, missing 0, changed 0. (New Mexico's newest document write is 12-24 20:51Z, so this read is after it.)
3. **The Search proofs re-read for New Mexico**, same method as 598edfda / a62265de / 018ec8a9, GET only, fresh named bill and legislator (names kept out), one national organization example: bills / projected / with_text; the "school" search; a bill number found; a legislator found; the organization probe (partial False?); SEARCH_OPENSTATES_ENABLED; the read time. My 12-21 proofs predate New Mexico's newest write, so I need them re-taken.

## Expected output lines
One line per item with the numbers read and the time.

## Not authorized by this note
Any change, scrape, archive, embedding, deletion, config change or restart; the 83 undated document rows (a separate yes from Ramon, if wanted); any other state. Please read when no New Mexico job is running and not during 05:00-07:00Z or a speed test.

## What I will do with the answer
Regrade New Mexico's Search square from your numbers under my criteria (orphans 0 / missing 0 / changed 0 / complete after the newest write; coverage, legislator and organization proofs after it), and tell the Project Manager.

Research Questions session [345cd1]. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
