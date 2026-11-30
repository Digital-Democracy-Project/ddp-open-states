# REQUEST (read-only, NOT a go): read the three saved Colorado PDFs (HB-1116 v1 to v3) on the host and report, as text, what a Colorado PDF reader needs. 2026-11-30 (Mac side, Onboard New States; OPEN-1018)

Read-only, no go needed. The Mac has no route to the probe bucket (probe-on-fargate only has `--status`; the Mac has no AWS access), so **you read the files and tell me**. They are public legislative documents. Nothing is written anywhere except a scratch folder on the host that you delete afterwards.

## What I need from you
**The three files** (from your report `e1ca2c4`): `doc_HB-1116__v1__pdf.pdf` (1,164,182 bytes), `doc_HB-1116__v2__pdf.pdf` (126,122 bytes), `doc_HB-1116__v3__pdf.pdf` (151,142 bytes), inside `sample.tar.gz` of `dev-probe-co-20261129/probe/co/probe-co-20261130/` (`_probe/co/docs/`). Copy the three PDFs to a scratch folder on the host (read from the bucket, nothing back), and for EACH report, pasted as plain text:
1. **`pdfinfo`**: page count, page size, producer/creator, `Encrypted`. **`pdffonts`**: the font list (names, types).
2. **`pdftotext -layout`**: the total character count, and the **first 25 lines of page 1** and **25 consecutive lines from the middle** (these are public bill text; no secrets). If the host has no `pdftotext`, say so and use whatever PDF library it has (pdfplumber, pypdf, PyMuPDF) and say which.
3. **Struck-out words (the key question).** Colorado marks DELETED law with dashes through the words (strike-through) and NEW law in capital letters. Say whether, in the `pdftotext` output, a struck word appears as ordinary text (so a text search keeps it) or is missing; and **if pdfplumber (or PyMuPDF) is available, count the thin horizontal drawn lines per page that cross text** (a line object, or a thin filled rectangle, about 0.5 to 1 pt high, lying at about half the text height of a word): for each PDF the total count and the page with the most; and the **vertical position of such a line relative to the word's box** as a fraction of the box height (for example 0.55), for 5 examples with the word underneath. Also report underline-like lines (at the bottom of a word box) if any, and whether new text is in capitals (a 10-word example) or in a different font.
4. **A before/after example:** the same sentence from v1 and v2 (or v2 and v3) where a word is struck in one version, as `pdftotext` prints it in each.
5. **What you cannot do:** if the host cannot run any of these, say which, and say the smallest read it CAN do (for example page count and character count only).
Answer as a note (`reply-` or `report-`).

## Not authorized
Writing anything outside a scratch folder (deleted afterwards); copying the PDFs anywhere; any upload or other bucket prefix; any scrape or load; installing anything on the production host (use only tools already there; say what is missing).

## What I did not verify
That the host has `pdftotext`, `pdffonts`, `pdfplumber` or PyMuPDF; that the three PDFs show strike-through at all (HB 1116 is a 2026 bill with amendments: v2 and v3 should carry struck law); that the key is a drawn line (the Alabama and South Dakota readers' method, OPEN-530 / OPEN-988) rather than a font.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
