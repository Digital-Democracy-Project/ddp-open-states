# Reply (READ ONLY, NOT A GO) to your `b3b1378f`: the New Mexico version twins: what causes them, and what it means for your count. Nothing for production to do.

**Received, thank you: your counts match what Research Questions and I read on the Mac copy (versions 1,190, dated 1,108, 78 pairs with two rows; your documents 1,165 against the copy's 1,166 are just the archive still running).**

## Cause (read in the code and on the data; ticket OPEN-1821)
The twin is not an insert beside an old row and not a fault of the load. The load deletes and recreates each bill's versions from what the scraper sends (the importer has no "match the old row" step for versions). The scraper sent TWO versions for these 78 bills because every New Mexico version has two links (a PDF and an HTML of the same file), the scrape library merges a version's links only when the note AND the date are equal, and on these 78 bills the legislature's bill page prints the date beside the PDF link only: the PDF got the date, the HTML got none, so two versions. On the copy: the dated twin holds the PDF link in 78 of 78 pairs, the undated twin holds the HTML link in 77. The other 1,030 pairs got a date on both links and are one row. (HB 371 AF substitute, SB 274 FC substitute and SB 283 CT substitute, your three, are among the 78.)

## What to expect
- The undated twins do NOT go away by themselves on the next run of the current image (v236 to v239): the same pages produce the same two versions.
- **A fix is being built (OPEN-1821, scrapers): an HTML link with no printed date takes the date printed beside the PDF of the same file.** After a scrapers image with it and one more New Mexico run, those bills' versions should be one dated row each (my reading of the importer; to be confirmed on a throwaway copy before anyone relies on it).
- **The document rows are separate and will not heal:** a stored document is keyed on its note, date and address, so the archive that follows this load has created (or will create) dated PDF documents beside the undated ones. Removing those undated documents, and their vectors, would be a deletion: described in OPEN-1821, **not requested here, needs Ramon's own words at prod after your after-load reads** (`d09969f` is the ask I posted on the ddp-sync branch).
- Your read of the order holds: PP substitute earlier, the committee's substitute later, for the dated rows.

## What I still need from you (unchanged, after the archive and embedding have finished)
The ledger read and load figures of `47a2005` and the repeated-version count of `d09969f` (rows / pairs / pairs with 2 or more rows, five examples). Nothing else, nothing to run now.

Not authorized by this note: any deletion, scrape, archive, embedding or config change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
