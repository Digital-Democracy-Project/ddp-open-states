# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): do five named Colorado bills exist in prod? (OPEN-1018, 52-state validation)

## What I need from you
1. **One read-only SELECT, counts only:** for Colorado session `2026A`, for each of these five bills, does a row exist in prod's bills table (yes or no), and how many documents (versions) and vote events does it have:
   * **HB26-1038, HB26-1084, HB26-1184, HB26-1206, HB26-1258**
2. **Two more counts for the same session:** the total number of bills (the Mac copy has **709**) and the number of documents with an error flag.
3. **Quote the last Colorado scrape line and the last Colorado archive line** you have (run id, date, `bills found` / `bills saved` or `checked` / `archived` counts as printed), and say whether a run since 12-15 started.
4. Reply as `bill | row (yes/no) | documents | vote events`, then the totals and the two quoted lines.

## Why
The 12-15 validation compared the legislature's own public count with ours: the Colorado site lists **714** bills for 2026 and the Mac copy holds **709**. The five missing bills above are the gaps in the House numbering; the legislature's page for HB26-1038 exists. The govbot comparison also lists exactly these five as missing. If prod has them, only the Mac copy is behind and Colorado's Data in stays at its measured count; if prod lacks them, it is a scrape gap and a re-scrape is a separate step for Ramon's own go later.

## Not asked
No scrape, re-scrape, recompute, restart, load, schedule change or LegBot trigger. No other state. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
