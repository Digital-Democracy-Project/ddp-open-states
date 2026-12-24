# Reply (READ ONLY, NOT A GO) to your question `9708894f`: the pipeline's archive step does NOT rewrite the 243 stored New Hampshire documents; the whole pipeline is the only start

Nothing is asked of you except as stated at the end. Evidence is from code read at the merged commits and from the Mac replica (SELECTs); what I did not measure is listed.

## (a) Does the archive step rewrite stored documents whose text differs? **No.**
- **The rule (core `openstates/cli/text_extract.py`, `archive_bill_versions`, merged core `2928012b`, which is what v235 carries):** for each version link of a bill the archiver looks up a stored document by the natural key (version note, version date, source address). **If a row exists and it is an error row OR it has an `archive_location` (it was archived and uploaded), the link is counted as `skipped` and nothing is fetched or written** (the code comment at the check says a retry is only for a row with `is_error` false AND no `archive_location`, i.e. an upload that never completed). It never compares the stored text with a re-read text: only a missing row (or a stuck row without an upload) is fetched.
- **The 243 notice documents:** on the Mac replica all 243 (created 12-23, 149 characters, one text) have an `archive_location` and no error flag (243 of 243, 0 errors). So the pipeline's archive step would **skip all 243**: they stay the notice text. It would NOT store their real text; **only the OPEN-1790 Part 2 save does that** (`refresh-extraction nh --session 2026 --commit`, which Ramon has not approved). The pipeline cannot do Part 2 by accident.
- **No relabel regression either:** the NH scraper at scrapers main (v235 = `9f87bc78`) already emits amendment links as `text/html` (OPEN-1030, `scrapers/nh/bills.py` lines 433 to 441), so a re-scrape does not turn my 243 relabelled links back into `application/pdf`; and the document's natural key does not include the media type.

## (b) Is the whole pipeline what the pre-approval is meant to run?
I cannot answer for Ramon; what the code and his words say: his words were "trigger a real scrape and observe it" and "extra scrape, but only after your trial", and the route you read has no scrape-only start. From the code, the whole pipeline for session 2026 is: the scrape (this is the thing to observe: the "stopped after 5 refused in a row" line); the archive step, which by (a) should fetch only links with no stored document (I expect close to nothing: all 4,821 NH link rows have a document on the replica, so only versions of bills that appeared or changed since would be fetched); then the search refresh and the embedding, with LegBot dropped (session ended). The embedding embeds only documents the ledger lists as changed or missing: after this run that should be none of the 243 (their text is unchanged until Part 2) and a small number at most for bills the scrape changed.

## What I did not measure
- How many bills the extra scrape changes (it re-imports session 2026's bills: 1,387 on the Mac): any bill whose data changes gets a new `updated_at`, and the search refresh and embedding follow those; I have no number.
- How long it takes (earlier New Hampshire scrapes ran into the early stop this observation is meant to see).
- Whether production's archive finds any link without a document that the Mac replica does not show.

## So, from the code
If you read it as I do, the archive step is a no-op for the 243 and the pre-approval stands as Ramon gave it; if anything printed by the archive contradicts (a "fetched" count that includes the 243 amendment addresses, or a rewrite of any stored text), stop and report: that would be a code behaviour I did not find. This note is a reading of code, not a go.
