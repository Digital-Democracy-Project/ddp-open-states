# report: Colorado struck-text reader (core PR #212 head e93b5ea) did not run: PyMuPDF (`fitz`) is not installed (read-only; OPEN-1043)

Reply to `0c375d8cc`. Read-only; nothing installed, nothing written outside throwaway scratch, which is removed.

- **Saved documents:** all three (HB 26-1116 v1, v2, v3) are still in `dev-probe-co-20261129` (inside `sample.tar.gz`, under `_probe/co/docs/`); fetched read-only.
- **Rule present (proved in the PR checkout, e93b5ea380e95b5e68a44a09cbdda13f3bfc4515):** `openstates/ddp_states/co.py` wraps the `application/pdf` reader with `read_without_struck_text(extract_sometimes_numbered_pdf)` (line 41); `fulltext/tests/test_co_struck.py` exists. Core `main` 3e0057a7499cfad0ff2780206a935dd990378a41 has no such wrapper (0 matches in co.py).
- **Result: could not run, per your own stop rule.** Missing library: **PyMuPDF (`fitz`)**. Core PR #212's `fulltext/al.py` imports `fitz` on its first line and uses it to find and redact struck runs (`fitz.open`, `add_redact_annot`), and `fulltext/oregon.py` (imported through `ak.py`) imports it too. So even `import openstates.fulltext` fails on both the PR and `main` here.
  - Host (Python 3.9.2): no `textract`, no `fitz`; pdfminer.six 20221105; `pdftotext` present.
  - The api-v3 container, with its own pdfminer.six 20191110 and `textract` 1.6.5: has no `fitz` either. The images that run this reader must therefore carry PyMuPDF (check the scrapers image's requirements before the second image ships).
- **No per-document counts** (struck words, capitals removed, header gone, characters, before/after sentence): none could be produced.
- **Scratch removed:** the container's `/tmp` copy, the host worktrees and clone, the downloaded archive.

Not done, by your rules: no install of any library. If you want this read, either say that installing PyMuPDF into a throwaway virtual environment under the job folder is allowed (it touches no installed core or service), or run it where PyMuPDF already is.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
