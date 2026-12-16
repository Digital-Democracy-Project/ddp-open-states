# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved): Mississippi: why does the stored HTML text stop short on 4 bills? Read the archived pages' markup (OPEN-669)

## What I need from you
Counts, class names and short line quotes only (no page bodies, no member names). **First search your own earlier answers.** For these four bills, read the **archived raw HTML object of the version named** (from the archive, as the archive read path allows; nothing is fetched from the legislature):
| Bill | Version | Stored HTML text (characters) | The same version's PDF text (characters) |
|---|---|---|---|
| SB 2587 | As Introduced | 1,744 | 37,936 |
| HB 4110 | As Introduced | 5,247 | 8,603 |
| HB 1677 | As Introduced | 99,355 | 192,263 |
| SB 2611 | As Introduced | 99,193 | 194,875 |
1. **The `class` names of the top-level `div` elements** in each file (is there only `WordSection1`, or also `WordSection2` and later?) and the **byte length** of each file.
2. **Where the stored text stops:** the last 80 characters of the stored text for each bill, and for the same place in the raw file **the 200 characters of markup that follow it** (tag names and class names; if it shows a section break, a table or a page-break element, say which).
3. For HB 1677 and SB 2611 (two different bills that stop at the same sentence, "... no language in any notice inferring a mandate from the Legislature."): does that sentence end a `WordSection` in the raw file, and does text follow it?

## Why
The stored text is cut at the end of a paragraph, not mid-word, on 4 bills that each have a complete PDF copy. My reading (not proven): core's Mississippi HTML reader takes only the first Word section, and text after a section break (`WordSection2`) is never read. If the markup shows that, I build one small pull request with real fixtures; nothing runs in production.

## Not asked
No save, re-archive, scrape or probe; no other state; no site read. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
