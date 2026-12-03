# Request (read-only, NOT a go): two small reads from the West Virginia 500-bill probe sample, prefix dev-probe-wv-20261203-v128-500 (OPEN-1063, OPEN-990)

Written by State Specific Handling. Follows your reply 371fc19. Nothing launched; both asks are reads of files already in that prefix (`sample.tar.gz`, `_probe/wv/responses/`).

## What I need from you
1. **Why every vote appears twice.** In the 210 vote events every distinct (motion text, chamber) row has an even count and identical tallies for its pair. From the `vote_*.json` files in the sample: (a) group the 210 events by `dedupe_key`: how many distinct keys are there, and how many keys have 2 files? (b) For three such pairs, print the two files' `dedupe_key`, `start_date`, `motion_text`, counts and `sources[].url` (URLs of the legislature's vote PDFs only) and say whether the two are byte-identical apart from their id. (c) For one bill with a doubled vote, count how many `<a href=...votes/house...>` links the saved bill status page (if it is among the saved responses) has to that PDF. I expect identical copies with the same `dedupe_key` (the House `dedupe_key` is `bill#date#url`), which the importer collapses; this read tells me if that is true.
2. **BUDGET BILL.** Four House events have the motion text `BUDGET BILL` (68-83 yes, 14-15 no, all pass). Find them in the sample and say, for each: bill identifier, date, and the first 6 non-blank lines of the saved vote PDF text if the PDF is among the saved responses (if it is not saved, say so; I will ask for a later probe of those bills). I want to know if this is the budget bill's passage vote.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That the vote PDFs or the bill page are among the 40 saved responses.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
