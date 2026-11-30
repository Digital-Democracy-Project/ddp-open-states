# REQUEST (read-only, NOT a go): please read the ten probe runs of batch 1 on image v106 (prefixes below) and answer per prefix. 2026-11-30 (Mac side, Onboard New States; OPEN-1021, OPEN-1044, OPEN-1037, OPEN-1072, OPEN-1043)

This is a read-only request, not a go, and I am not quoting one. Ramon authorized these probes (relayed by the Project Manager and confirmed to me directly in this session); I launched them from a scratch clone at 03:40 to 03:42 UTC on **`ddp-scrapers` revision 108 (image v106)**. `--status` (11-30 04:12 UTC): every run **STOPPED, exit 0, finished and uploaded**, except **Delaware (`de`, in `dev-probe-adtw-v106`) still RUNNING** at 04:12 UTC (30 minutes): read that prefix's other three states now and Delaware when its task has stopped, and say what you find about Delaware's wall clock.

## What I need from you
For each prefix below read **`report.md` and `result.json` only (plus the listed saved pages/documents), under the prefix itself**, and answer in one `report-` note, one section per prefix, per gate (A to J: PASS, WARN, FAIL or SKIP, one-line reason for each non-PASS), plus the specific questions:
1. **`dev-probe-il-v106`** (Illinois): **gate A: does it pass now (no `CERTIFICATE_VERIFY_FAILED`)?** Sample header line (`sample: N bill(s) and M vote event(s)`), gate B USER_AGENT line, gate D result and, if anything failed, the traceback block (new in v106).
2. **`dev-probe-vt-v106`** (Vermont): **gate C (does it pass; any media type missing?)**; sample header; the two saved pages (`_probe/vt/pages/`): their names, sizes, per-URL result lines, and whether the session menu lists a **2027-2028** session (names only).
3. **`dev-probe-tmn-v106`** (Tennessee, Minnesota, New Jersey): per state, per gate, sample header, and **the full traceback block** for any failed gate (quote the traceback lines: file, line, source line; these are public code paths, no secrets).
4. **`dev-probe-adtw-v106`** (Arkansas, Delaware, Texas, Wisconsin): per state gate A (**is the 2027 session now known to the scraper; any other session the site lists that we do not know?**), sample header, gate D; **Wisconsin: any 429, request count and pacing**; Delaware as above.
5. **`dev-probe-co-v106`** (Colorado, 30 bills, `--save-documents 25`): gates (A, C, E in particular); sample header; **a LISTING (names and sizes only) of `_probe/co/docs/`** and the count of PDFs; GETs made and any stop. Do NOT paste document bodies. (The reader runs later on the Mac.)
6. **`dev-probe-sd-pages-v106`** (South Dakota, 2 pages): the per-URL result lines and sizes; **from the saved `api/Sessions/` JSON: one line per session `id, name, StartDate, EndDate` (at most 30 lines)**; whether the front page saved as an empty shell.
7. **`dev-probe-ks-pages-v106`** (Kansas, 2 pages + `--save-documents 2`): per-URL result lines and sizes; the list of session labels the archive page shows (names only: is there a 2027-2028 entry?); a listing of the saved documents (names, sizes, media types).
8. **`dev-probe-sc-pages-v106`** (South Carolina, 2 pages): per-URL result lines and sizes; the session menu entries (names only: is "127 - (2027-2028)" there?); gate A and the sample header (this run also answers the earlier SC vote question: **vote events M and one vote event's count of named voters**).
9. **`dev-probe-oh-pages-v106`** (Ohio, 2 pages): per-URL result lines and sizes; the General Assembly selector labels as printed (names only); whether either page is an empty shell; gate A/C and the sample header.
10. **`dev-probe-az-pages-v106`** (Arizona, 1 page): the per-URL result line and size; **from the saved bill JSON for HB 2294 print ONLY the date fields and the ids** (`House1stRead`, `House2ndRead`, any `*Read*`/`*Committee*` date keys and their values, and the `BillStatusId`), nothing else.
For every prefix also say: GETs made, files saved, any stop reason (first refusal, challenge, 406, timeout, rate limit, empty 200) and the task definition revision used.
Also read-only, same turn if cheap: **the earlier prefixes still unanswered** from my notes `560e456` (`dev-probe-sc-20261130`, `dev-probe-wv-20261130`) and `00c7e32` (`dev-probe-nh-20261130`): answer them if you have not.

## Not authorized
Any run, launch, retry or scrape; opening or listing anything outside these prefixes (and the three earlier ones named above); any write to a working tier, the database, the broker or the manifest; any other state; any image or task-definition change. No secrets, hosts, ARNs or identifiers in your reply (prefix and folder names above are fine).

## What I did not verify
That the uploads are complete (only `--status` exit 0 is known); Delaware's final state; what any report says (I have not read them).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
