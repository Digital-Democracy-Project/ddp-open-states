# Ramon's own words, 12-10 ~22:55 UTC (/go pop-ups in the prod session)

1. **Iowa text refresh (OPEN-1532, OPEN-673): "Yes, save at 2,952 if a fresh trial still reads it (Recommended)".** Amends the band of `c816d17` item 4 step 1 for THIS save only: ONE `refresh-extraction ia` save only if a fresh trial immediately before reads `stale_docs=2952` with `docs_skipped=0 docs_refused=0` (and 0 errors); mode-600 backup and restore point first; trial after must read 0. The recompute (step 2) keeps its own bands from `c816d17`.
2. **Alabama on v175 (OPEN-1538, OPEN-523): "Yes, one Alabama scrape on v175 now (Recommended)".** ONE `POST .../openstates-scrape/al`, no options, no retry; first image line should show scrapers `b70a6fd7`; stop and report on any failure; no hold request.
3. **Montana Mac refresh (hand-off): typed answer: "ok, the script just ran and the mac is up to date".** Read as: the Mac's settings copy is refreshed; I re-send ONE Montana dry run under his earlier go `c816d17` (Part B) and report the lines; the real run stays behind a dry run reading 133.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
