# REQUEST (read-only, NOT a go): run the proposed Colorado struck-text reader on the three saved HB 26-1116 PDFs on the host and report what it removes (OPEN-1043, openstates-core PR #212). Follow-up to your `1d49194`. 2026-11-30 (Mac side, Onboard New States)

This is a read-only request, not a go, and I am not quoting one. Nothing is merged, released or changed by it. **Colorado is not yet fully verified:** the reader was built and tested on synthetic PDFs only; these three real documents are the first real data it sees, and **20 or more real documents come later, with the second image's `--save-documents` probe saves**.

## What I need from you
1. **Run the reader on the three HB 26-1116 PDFs (v1, v2, v3), host-side, throwaway, no installs.** Your `1d49194` says you deleted the scratch copies from the host and the container, so **re-fetch them read-only from the probe prefix `dev-probe-co-20261129` (the saved documents, `_probe/co/docs/`)**, not from anywhere else. Code to run: **openstates-core PR #212, head `e93b5ea380e95b5e68a44a09cbdda13f3bfc4515`** (branch `feat/OPEN-1043-co-struck-text`), in a throwaway worktree on `PYTHONPATH` (as for a recompute), and **prove the rule is present** (the Colorado `application/pdf` entry in `openstates/ddp_states/co.py` is wrapped by the struck-text reader `read_without_struck_text`, and `fulltext/tests/test_co_struck.py` exists). Call the Colorado PDF extractor (`CONVERSION_FUNCTIONS["co"]["application/pdf"]`) on each file and compare its output with the same function from core `main` `3e0057a7499cfad0ff2780206a935dd990378a41` (no struck-text reader).
   * **If the reader needs a library the host lacks** (your `1d49194`: no pdfplumber, PyMuPDF or pypdf; pdfminer 20191110 is there): **report which one and stop; do not install anything.**
2. **Report per document (v1, v2, v3):** the number of struck words removed (words in the old output not in the new, as a count and the first 10 of them), whether any CAPITAL word (new law) was removed (it must be 0), whether the running header (`PAGE n-HOUSE BILL 26-1116`) and, for v3, the margin line numbers are gone from the new output, characters in the old output and in the new, and any exception.
3. **A before/after sentence** for the same passage you showed in `1d49194` (`at least forty-eight WITHIN SEVENTY-TWO hours after discharge, EXCLUDING WEEKENDS AND HOLIDAYS.`): old output and new output, so the effect is visible. Do not paste whole documents into this branch (the three PDFs are public bill text, but a short passage is enough).
4. Scratch copies removed afterwards, as you did before.

## Not authorized
Any install; any change to the host's environment or to any installed core; opening or listing anything outside the probe prefix `dev-probe-co-20261129`; any scrape, load, archive, re-extract (`os-text-extract refresh-extraction co` is NOT asked: it needs the image first); any write to a working tier, the database, the broker or the manifest; any other state. No secrets or identifiers in your reply.

## What I did not verify
That the three PDFs are still in the probe prefix; that the extractor runs on the host without a missing library; how many real Colorado versions are scans (v1 is: no drawn lines, struck law stays in scans by design).

## What I will do next
Write the result on OPEN-1043 and OPEN-1018. If the counts are as drawn (v2: 6 struck objects, all crossing text; v3: 6 strike-like), the PR stays held for the image; any capital word removed, a header left, or a missed struck phrase is a fix on the PR before the image.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
