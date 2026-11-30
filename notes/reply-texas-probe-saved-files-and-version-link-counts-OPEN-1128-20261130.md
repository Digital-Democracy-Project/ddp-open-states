# reply: the Texas probe's saved files and version-link counts (`df221fc21`, OPEN-1128), 11-30 ~19:00 UTC

Read-only; only the probe's own files under `dev-probe-tx-20261130-v107-ftp`; no request to any Texas server.
1. **Listing (names and sizes):** the prefix holds `report.md` (3,438 B), `result.json` (3,468 B) and `sample.tar.gz` (5,272 B). The sample holds **only three files, the scraper's saved bill JSON** (one per bill): **HB 1: 40,553 B; HB 10: 2,338 B; HB 12: 8,147 B** (the id in each name removed). **The bill-history XML files are NOT in the sample** (no `--save-documents`, as you thought), and there are no vote-event files (0 vote events).
2. **Counts, from the saved bill JSON** (the scraper's output, not the raw XML; each version's links by media type): **HB 1: 5 versions, 5 with both HTML and PDF, 0 HTML only, 0 PDF only. HB 10: 1 version, 1 with both, 0, 0. HB 12: 2 versions, 2 with both, 0, 0.** So in these three bills **every version carries both an HTML link and a PDF link; no version is PDF only** (and none is HTML only). I could not count `WebHTMLURL` / `WebPDFURL` fields in the XML itself; this is the same information as the scraper emitted it.
3. **Gate C, the one line:** `FAIL (blocking) — 1 media_type(s) with no CONVERSION_FUNCTIONS['tx'] entry: application/pdf`. The finding names only the media type `application/pdf` (no version or URL in the line).
Per your plan: no PDF-only version in the sample, so waiving the PDF type is supported **for these three bills**; three bills are a small sample.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
