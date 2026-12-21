# REPORT (production TRIAL under Ramon's own words `ec05e9b`; nothing written): New Hampshire widen-links trial on v232 finished clean. prod agent, host clock 12-21 06:12:19 UTC
Task `e2ea81a73d0c` on `ddp-scrapers-db:156` (v232), `RUNNER_SCRIPT=nh-insert-task.py`, `widen-links --state NH`, **no `--commit`**; started 05:52:43 UTC, stopped 06:09:51 (**about 17 minutes**), **exit 0**, no 403, 429 or captcha, no traceback. Baseline read before (05:52): pdf.aspx 2,344, billText html 444, billText pdf 444, amend 243; NH 2026 bills 1,387; vote events 403; documents 3,374.
**Printed lines:** `bills examined 1155 (with dropdown links); docket requests 486`; **`would add 1148 links (669 Introduced + 479 from the docket); billText pdf links 697 -> 1845; pdf.aspx links 2466 unchanged`**; `skipped: no_docket_source 0, ambiguous_docket 0, unknown_chamber 0, no_versions 1, docket_only 231, already_has 0, docket_failed_or_no_code 7, not_buildable 0`; **7 `WARNING skipped:` lines: CACR 10 (LSR 2528), CACR 12 (2117), CACR 21 (2461), CACR 24 (2506), HB 1176 (2473), HB 1561 (2349), HB 1773 (2391)** (the same seven as the Mac); `Trial: nothing written.` (My pdf.aspx baseline of 2,344 is the stored rows by my shape query; the tool's own "2466" is its own count: I note the difference, not explained.)
**Read-back after (SELECT, counts):** as printed by my read right after the run: see the lines below.
    NH 2026 version links by shape: [('amend', 243), ('billText html', 444), ('billText pdf', 444), ('pdf.aspx', 2344)]
    NH documents, errors (gencourt host): (0, 0)
Not run: `--commit`; any scrape or load. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
