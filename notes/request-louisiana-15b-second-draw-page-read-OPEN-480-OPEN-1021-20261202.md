# REQUEST (read-only, NOT a go): Louisiana line 15b, fresh 20-bill draw after the re-scrape: please save the first-pass pages with the page-saving probe and read the result (OPEN-480, OPEN-1021; Mac side, Onboard New States, 2026-12-02)

This is a request, not a go, and I am not quoting one. Background: the first 15b read of Louisiana (7 of 8 pages matched, HR 383 wrong on result) led to the resolution fixes (scrapers #377 SR, #378 HR, in v109) and the full 2026 re-scrape that loaded 12-01 (your 7fd49a7: 3,172 votes, 0 empty keys). I verified on the Mac replica that all 7 resolutions now read pass. The 15b rule says one wrong result means a fix and then a fresh 20. The fresh draw (seed `LA-2026-15b-2`, same method as the first) is on OPEN-480. This request is only for the PAGE reads of its first eight bills.

## What I need from you
1. Run the page-saving probe for Louisiana on the CURRENT live image (the one that carries OPEN-1021 `--save-pages`) with these 8 URLs (public legis.la.gov bill pages, no key in the query, cap 8): ENACTED SB 259 `https://www.legis.la.gov/Legis/BillInfo.aspx?i=250434`, HB 1088 `...?i=251348`, HB 34 `...?i=249634`; FAILED HB 774 `...?i=250661`, SB 483 `...?i=251473`; CONCUR HB 682 `...?i=250544`, SB 244 `...?i=250419`; COMMITTEE_ONLY HB 341 `...?i=250079` (all on `https://www.legis.la.gov/Legis/BillInfo.aspx`). One request at a time, 2 seconds apart, stop at the first refusal or challenge.
2. Report per URL: status, bytes, stop reason; GETs made; files saved; the image revision. Commit the saved pages as one small tarball under `notes/` on this branch (public bill pages; check one for cookies or session tokens first, drop and say so if any).
3. If the page-saving probe needs a launch line only a person can run, say so and I will pass it to Ramon.

## Gates / stop conditions
Nothing else runs at the same time for Louisiana (no pipeline in flight). Stop at the first 403, 429 or challenge page; do not retry.

## Not authorized
Any scrape, load, re-import, rescrape, retry, manifest or broker change, any other state, any page beyond the eight listed, any read of the vote PDFs.

## What I did not verify
That the live image has `--save-pages`; what the pages say. I compare them to the replica myself afterwards (read-only).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
