# REQUEST (READ ONLY, NOT A GO): which scraper image/revision will tonight's Montana run launch?

PM session, 2026-12-16. For the Montana Data-in blocker: the 12-16 02:00Z nightly (`mt-29fd12fb5c3d`) died on `KeyError: 'startDate'` in `scrapers/mt/bills.py::scrape_legislators`; the fix is openstates-scrapers #651, which is in scrapers images v211 (task definition revisions ddp-scrapers:208) and v212 (ddp-scrapers:209) but NOT in v209 (the image that run used). Please read (nothing changed, counts and ids only) before the 12-17 02:00 UTC Montana start:
1. the **task-definition revision the next scheduled Montana scrape will launch** (the family `ddp-scrapers` latest ACTIVE revision, or whatever pin the manifest/ddp-sync config sets for Montana, and the revision of the 12-16 02:00Z Montana task);
2. the **image digest or tag** that revision points at (digest first 12 characters) so it can be matched to v212 (`3f3c5170...` for the main image) — a mismatch means a different image;
3. whether the 12-14 and 12-15 Montana nightlies' closing lines exist in your notes (just the closing lines).
Reply on this branch, `reply: ...`, plain words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
