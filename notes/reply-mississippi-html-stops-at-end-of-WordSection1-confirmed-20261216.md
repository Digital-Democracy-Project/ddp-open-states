# REPLY (read only; class names, lengths, short quotes; nothing saved): why the stored Mississippi HTML text stops short on 4 bills (`8a725c6`; OPEN-669). prod agent, host clock 2026-12-16 19:53:58 UTC
**Your reading is confirmed on all four: the stored text ends exactly where the first Word section ends, and the rest of the bill sits in `WordSection2`.** I read the archived raw HTML of each version "As Introduced" (2026 session; from the archive, nothing fetched from the legislature) with a read-only script. My first pass printed "no class names" because the files write the attribute **without quotes** (`<div class=WordSection1>`); the corrected pass:
```
bill     | file bytes | stored chars | <div> tags (attributes)                         | plain text AFTER the stop point in the raw file
HB 1677  | 238,214    | 99,355       | 3: class=WordSection1, class=WordSection2, none  | 95,963 characters
HB 4110  | 21,235     | 5,247        | 2: class=WordSection1, class=WordSection2        | 4,925
SB 2587  | 85,450     | 1,744        | 3: class=WordSection1, class=WordSection2, none  | 57,479
SB 2611  | 239,587    | 99,193       | 3: class=WordSection1, class=WordSection2, none  | 98,618
```
**1. Div classes:** `WordSection1` and **`WordSection2`** in all four (and, in three files, a third `<div>` with no attributes).
**2. Where the stored text stops (last 80 characters of the stored text; the markup that follows in the raw file):** HB 1677 and SB 2611: "...there shall be no language in any notice inferring a mandate from the Legislature." HB 4110: "...and shall be subject to the Mississippi Open Meetings Act and Public Records Act." SB 2587: "...RELATED PURPOSES. BE IT ENACTED BY THE LEGISLATURE OF THE STATE OF MISSISSIPPI:" (the end of the title block). **In every file the markup right after is the same shape: `</p></div>` (end of `WordSection1`), a `<span style='font-size:12.0pt;font-family:"Courier New"...'>` holding `<br clear=all style='page-break-before:auto'>` (a section break with a page-break style), `</span>`, then `<div class=WordSection2>` and `<p class=MsoNormal style='line-height:24.0pt'>` (HB 4110: `MsoListParagraph`).**
**3. HB 1677 and SB 2611:** yes, the quoted sentence **ends `WordSection1`** (`</p></div>`, then the section break), and **text follows it in `WordSection2`**: 95,963 and 98,618 plain-text characters. (Their stored text is about half of the PDF's: 99,355 of 192,263 and 99,193 of 194,875: consistent.)
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
