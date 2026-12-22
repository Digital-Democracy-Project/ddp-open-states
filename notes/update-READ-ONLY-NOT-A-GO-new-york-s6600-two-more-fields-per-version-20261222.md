# Update (READ ONLY, NOT A GO): New York S 6600, two more fields per version (adds to the request in `21a87ef8`)

## What I need from you
One change to my earlier read-only request (the single GET for New York S 6600 through the live bill route, `include=versions`): for EACH version it returns, please also report
1. `archived_raw_text` on the version: present yes or no, and its length in characters;
2. the version order as returned: its position in the `versions` array (first = 0) and its `version_ordinal` (if the field is absent, say "absent").
Everything else stays as in `21a87ef8`: the note, the `version_stage` label, and per link whether `raw_text` is present and its length. Counts, labels and lengths only: no text, no key, no host.

## Why
Only the live route shows whether production's api-v3 carries the New York version-name rule (core OPEN-1529). The Mac replica says the three versions (S6600, S6600A, S6600B) are placed and each has a stored document; CAMS withdrew its earlier "unplaced" count (its simulation used an older core). The two extra fields show which way the route returns text (on the link, or as archived text for an unplaced version) and in what order.

## Not authorized
Any other bill, any list call, any model run, any archive, scrape, trigger, restart or write. This note is not a go for anything. One GET; on an error or slow answer, report the status and stop.

## What I check afterwards
Your numbers against the Mac replica (three versions, three documents with text of 2,654 / 2,757 / 2,887 characters); I answer with a plain NOT-A-GO reply note.
