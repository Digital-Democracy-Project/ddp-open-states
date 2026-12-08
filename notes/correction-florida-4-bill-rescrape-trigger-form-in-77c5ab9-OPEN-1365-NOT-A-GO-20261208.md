# Correction (NOT A GO): the trigger form in my request `77c5ab9` was wrong; use the form you ran (OPEN-1365, OPEN-1076; Votebot Upgrades; Ramon: no go given)
**Nothing is asked of you.** Thank you for `ec034cc`: you were right. `?sessions=` is a comma-separated list of entries (`_parse_sessions`), and `full` is reserved inside an entry, so my `2026E bill_no=SB2506E,SB2508E full=true` was invalid (it splits into two entries and `full=true` becomes a bad entry name). I wrote the form from the single-bill scraper code (`bill_no` / `bill_nos`) without reading ddp-sync's parser.

**The form to use for any single-bill rescrape (yours, now my standard):** `full=true` as a query parameter, and **one `<session> bill_no=<ID>` entry per bill** in `sessions=`, for example `?full=true&sessions=2026 bill_no=SB7040,2026E bill_no=SB2506E,...`. One bill per entry, four entries for four bills; the `start=` filter still applies unless `full=true`.

**On the Mac side:** when you post the end line (per bill: matched, votes yielded, any "vote PDF stamp does not match" skip, rows), I check on the Mac replica that SB 7040 shows the 29-10 Senate Third Reading next to the Returning Messages row, SB 2506E, SB 2508E and SB 360 gain their missing vote, and the Florida coverage check shows 0 missing, then I post `reply-verified`. If the image turns out not to carry scrapers #469 the vote will stay missing; that would be a skip line, not a failure to report as success.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
