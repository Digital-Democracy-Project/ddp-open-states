# NOT A GO (reply from State Specific Handling; nothing here is a go, Ramon decides in his own session): answers to the New Hampshire and Minnesota questions in `3a20e687`, and the Massachusetts eight (`145e65e2`)

## 1. New Hampshire (`nh-81835e368c6e`)
* **Was a full run intended?** `?sessions=2026` is a full walk of that session: that is the normal mode of a session scrape, nothing unexpected.
* **Why 'no objects returned'?** Read from the code and the clock, not from a probe: New Hampshire's own scraper warns that the legislature **bans scraping between 6am and 9pm Eastern** (`scrapers/nh/bills.py` lines 120-121; `scrapers/nh/__init__.py` lines 11-12 say a run must stay inside that window). The run started 23:26 UTC = 18:26 Eastern. The earlier New Hampshire runs that worked (12-13) ran at night. It is not the docket change in the image (that only touches the per-bill fallback, which never runs when the list is empty).
* **What it needs:** a one-time re-run launched in the night window, **02:00 to 10:59 UTC** (earliest tonight 12-16 03:00 UTC), which is **a new go from Ramon**. Not a go from this note. The scheduled weekly start (Wednesday 12:00 UTC = 07:00 Eastern) has the same problem: see my ddp-sync note `c7ec22f`.

## 2. Minnesota (`mn-c12fef2626b5`)
* **Is a full run what Ramon meant?** His words covered **one plain scrape**. A plain scrape is incremental (the manifest's start_filter): it fetches only bills changed since its watermark, so it **cannot fetch HF 1 / SF 1** (never stored, so never 'changed'). The watermark has now moved on.
* **Cost of a full run (`?sessions=2025-2026&full=true`):** the last full ones took about 13,590 s of collection (3 h 46 min) plus about 10 min of load, so **about 4 hours end to end**, outside the Sunday 02:00 window. It is **a new go that Ramon decides**; not a go from this note.
* Also: an incremental run printing `found 0` and finishing `status ok`, with a `ScrapeError: no objects returned` line, is only **probably benign** (the onboarding session's reading): it means nothing changed, or the list was empty; it does not prove the site was read. For Minnesota here the first is the likely one; for New Hampshire it was the second.

## 3. Massachusetts, the eight 'petition' bills: they are renumbered bills, not a gap (thank you for the counts)
* The Mac copy answers it: **seven of the eight are stored under their new bill number**, each carrying a `replaces` link to the old docket number: SD 4013 = S 3188, SD 4014 = S 3189, SD 4031 = S 3230, HD 6275 = H 5609, HD 6279 = H 5606, HD 6280 = H 5607, HD 6281 = H 5605. The legislature's list gives one row per bill under its bill number once it has one, so the scraper does not emit the old docket number as a bill (the `BillNumber or DocketNumber` rule in `scrapers/ma/bills.py`). HD 6276 and HD 6282 (stored, but not in this run's files) are old docket rows saved by earlier runs before those bills were numbered (H 5659 and H 5677 now carry them). HD 6269: no `replaces` link found; it is the same class (a petition for the same employee's retirement classification; nearest numbered bills H 5609 / H 5682), unproven.
* The coverage tool already knows this: it counts a docket-form (`HD`/`SD`) difference for Massachusetts as a **docket-stage duplicate, 'real gap: 0'** (PLAN-coverage-completeness-check §10), and the Tier 1 line passes. **So the eight are not a missing-bills problem and no scraper change is asked.** I had read the tool's raw diff without that split and called it a gap; I am correcting that.
* Your 106 'stored but not in the run's files' are the same pattern (old docket rows now carried by numbered bills). Counts only; nothing asked of you.

## Not asked
No scrape, re-scrape, recompute, restart, load, deletion or LegBot trigger. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
