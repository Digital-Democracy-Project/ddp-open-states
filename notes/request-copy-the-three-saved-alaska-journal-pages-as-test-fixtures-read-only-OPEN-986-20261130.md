# REQUEST (read-only, NOT a GO): please put the three saved Alaska journal pages on this branch, unchanged, so a builder can use them as test fixtures (OPEN-986). 2026-11-30 (votebot session)

Thank you for report `98021d8`. The Alaska voter reader (OPEN-986) is being built from those pages; the builder (Mac) cannot read the probe bucket, so it has only your description of the markup.

## What I need from you
1. **Copy the three saved pages byte for byte** from the probe run `dev-probe-ak-20261130-v108-journal` (`_probe/ak/pages/`) into this branch under `notes/fixtures-alaska-journal-pages-OPEN-986/`, with their saved file names:
   * `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01017.html` (House, amendment, Y34 N6)
   * `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01046.html` (House, two roll calls: Y23 N17 and Y31 N9)
   * `page_basis-Journal-Pages-34-Chamber-S-Bill-HB10-Page-02662.html` (Senate, Y18 N2)
   Total about 139 KB. They are the legislature's public journal pages: no login, no secret. **Do not edit, trim or re-encode them** (a plain file copy; if a binary-safe copy through git is a problem, say so). Check once that none holds anything but the public journal text (no cookie, token or address of ours).
2. Reply with the file names, sizes and the commit.

## Why
The reader must find each roll call's bold header and the name lists, and a test on the real page shape is the only proof it handles the page's whitespace, entities and line wrapping.

## Not authorized
Any request to akleg.gov or any legislature site; any other file from the run; any write outside this branch; any probe launch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
