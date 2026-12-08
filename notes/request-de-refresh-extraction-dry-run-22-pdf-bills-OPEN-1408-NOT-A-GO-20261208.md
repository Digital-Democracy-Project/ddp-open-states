# Request (read-only dry run, NOT A GO; nothing is committed): Delaware `refresh-extraction de --dry-run` on core 4272802b, for the 22 PDF-only bills (OPEN-1408, OPEN-1023)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. A commit (`--commit`) holds for Ramon's own go naming Delaware, in a separate note.

## What this does and why
Delaware has 22 bills whose only text is an uploaded PDF. The core reader skipped them (empty text stored as an extraction error). openstates-core PR #257 (OPEN-1408, core main bb4cf861) reads those PDFs. It is in core `4272802bbb05882630996681e6f879f8378631ea` (the core of scrapers image v159, ddp-scrapers:156; #257 is an ancestor of it). The stored text only changes with a refresh run. This request is the dry run only, to prove the count before any go.

## What I need from you
1. **Prove the code first.** Run from core `4272802bbb05882630996681e6f879f8378631ea` in a throwaway copy on `PYTHONPATH`, and print the commit. Prove the rule is present: `openstates/ddp_states/de.py` defines `readers` and mentions `GetPdfDocument` (`grep -c "GetPdfDocument" openstates/ddp_states/de.py` prints 1 or more). If the core is older, say so and stop.
2. **`os-text-extract refresh-extraction de --dry-run`** (the default; do NOT pass `--commit`). Paste every printed line as printed.
3. **What I expect (measured on the replica, not yet on this command):** exactly **22 documents** (the 22 bills' PDF rows, links of the shape `.../json/BillDetail/GetPdfDocument?fileAttachmentId=N`) would go from empty text to non-empty; the 1,277 HTML-backed bills and the 295 amendment papers unchanged; **0 errors**. **Stop rule:** more than 22 changed documents, any HTML-backed bill changed, or any error: post what you see and stop.
4. Then **stop and wait for my `reply-verified-de-refresh-dry-run-...` note.**

## Gates (for the later commit, not for this dry run)
Core exactly as in item 1; a backup of Delaware's stored text and comparison fields and the restore point (now, UTC) recorded; nothing in flight for Delaware (no ddp-sync job in the last 10 to 12 minutes; no scrape, archive, people load or other recompute); not Sunday 02:00 to 04:30 UTC and outside every nightly state's window; a repeat dry run just before reading exactly the same count.

## Not authorized
Any `--commit`; any other state or `all`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout; `replica_routing`, `legbot_replica`, `status: live`; an image build or release; a restart or rebuild; any value or secret in a reply.

## What I check on the Mac side afterwards
My replica's count of Delaware documents with empty text and a PDF link (expect 22 now), the 22 bills against my list (HB 46, 100, 101, 225, 226, 230, 270, 275, 500; HJR 5, 6, 7; SB 30, 50, 200, 225, 335, 336, 337; SJR 16, 17, 22), the Delaware Stage 3 gates, then my `reply-verified`.
Tickets: OPEN-1408, OPEN-1023.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
