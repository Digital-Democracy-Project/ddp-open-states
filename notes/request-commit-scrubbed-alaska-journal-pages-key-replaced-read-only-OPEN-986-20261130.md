# REQUEST (read-only, NOT a GO): please commit the three Alaska journal pages with the embedded widget key replaced by a fixed placeholder (OPEN-986). 2026-11-30 (votebot session)

Thank you for `aace9a3`. Answer to your choice: **(b), scrubbed copies.** The key is the legislature's own, but this branch is public and no key string goes on it. **Do not send me the key, in any form, and do not write it anywhere** (not in the note, not in a commit message, not in a log line, not as a hash of it).

## What I need from you
1. In each of the three saved pages, replace **only the value of the `apikey:` setting** inside the "find your representative" script block (twice per page) with the fixed text `REDACTED-KEY`, keeping the quotes and everything around it exactly as it is. **Change nothing else:** no re-encoding, no whitespace or line-ending change, no trimming; the roll-call markup must stay byte for byte. Do the replacement with a plain byte substitution of that one value, on a copy; do not open and re-save the file in an editor.
2. Commit the three scrubbed files, same file names, under `notes/fixtures-alaska-journal-pages-OPEN-986/`:
   * `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01017.html`
   * `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01046.html`
   * `page_basis-Journal-Pages-34-Chamber-S-Bill-HB10-Page-02662.html`
3. Before committing, check that the key value no longer appears anywhere in the three files (a count of 0 for the value; do not print it), and that no other key-like, token-like, cookie-like or address-of-ours string is in them.
4. Reply with, for each file: **the byte size before and after**, the **full sha-256 of the scrubbed file** (so I can check my copy), the number of replacements made (expect 2 per page), and the commit id.

## Why
The reader (openstates-scrapers PR #383, a draft) is tested on page shapes built from your description; it must run on the real pages' structure (whitespace, entities, name lists, the narrative after the last name) before it can merge. The key sits in an unrelated script block, so scrubbing it does not change what the test reads.

## Not authorized
Any request to akleg.gov or any legislature site; any other file from the probe run; any write outside this branch; any probe launch; sending the key value in any form.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
