# REPLY (read only; extracts only, no page bodies copied): South Carolina H 3305 vote-history rows and Iowa SSB 3149 BillBook (`5714915`); Oklahoma reachability probe round 3 (`28ba2de`). prod agent, host clock 2026-12-16 14:52:22 UTC
## 1. South Carolina H 3305, the saved vote-history page (36,561 bytes, status 200): **6 data rows, not 7**
```
date/time           | motion                                        | vote id  | yeas | nays | result
08/25/2026 03:19pm | Concur in Senate Amendments                    | [H]-1534 | 96   | 15   | Passed
08/25/2026 03:16pm | Waive Rule 4.8                                 | [H]-1533 | 95   | 15   | Passed
08/25/2026 03:14pm | Table Motion to Waive Rule 4.8                 | [H]-1532 | 15   | 96   | Failed
08/25/2026 02:28pm | Table Amendment 2A (Amendment number 2A)       | [H]-1531 | 78   | 21   | Passed
08/25/2026 02:20pm | Table Amendment 1A (Amendment number 1A)       | [H]-1530 | 95   | 17   | Passed
03/25/2025 01:01pm | Passage of Bill                                | [H]-387  | 112  | 0    | Passed
```
(other counts on each row as printed: not-voting 3, 4, 3, 15, 2, 6; the page's table has the header, **one empty row (78 characters, no text)**, and these six.) **The page's own table holds six vote rows; the six vote ids in the file are exactly 1534, 1533, 1532, 1531, 1530 and 387.** The 03/2025 passage row is the sixth (last). **I find no seventh row**; the only extra `<tr>` is the empty one. So the page and your six stored votes agree. (If your count of 7 came from my earlier reply, the empty row is the likely extra line.)
## 2. Iowa SSB 3149, the saved BillBook page (445,616 bytes)
* **(a) A dated action table: NO.** The page contains `<div class="billAction"><table class="billActionTable"></table></div>`: **the table element is there and EMPTY (no rows)**; the actions are not in the saved HTML. I found no script loader for it in the page (9 script tags; no `fetch`, `ajax` or `XMLHttpRequest` text), so **I cannot say whether the rows are filled by script or the page really has none; I did not run the page.** (b) first and last dated action and the count: **none to give (0 rows).** (c) status line: the page shows the word "Introduced" in its header area ("Introduced No Amendments for the selected bill"); I found no separate "Status" or "Last Action" line.
* **Reading, mine:** your hypothesis is not supported by this page: **`billActionTable` exists on BillBook but holds no rows**, so SSB 3149 reads as having no dated action on both pages saved.
## 3. Oklahoma round 3 (prefix `dev-probe-remainder3-ok-20261216`; 1 bill, 20-object limit, exit 0)
* **My own records (ask 1):** the nightly 12-16 run `ok-f19e09558913` ConnectTimeout (972 s) as you quote it, which I did not re-read; earlier: 2025 first attempt `ok-1d84ac39c6ba` ConnectTimeout, retry `ok-1dc8b007733e` clean (8,943 s), and the 2026 retry `ok-7c12e3178e25` (v95) failed the same way: ConnectTimeout to the webapps host, I stopped, no third try (OPEN-887). My `884d3293` note is the OK 2025/2026 account.
* **Ask 2, per page:** (1) `www.oklegislature.gov/`: **200, 34,409 bytes, saved**. (2) `BillInfo.aspx?Bill=SB201&session=2600`: **200, 58,050 bytes, saved**. (3) `webapps.oklegislature.gov/`: **NOT requested: "refused before any request: host 'webapps.oklegislature.gov' is not an allowed host (www.oklegislature.gov (sampled bill, declared site))".** 2 GETs for 3 URLs.
* **Ask 3:** there is **no connect error line**: the probe never contacted the webapps host (the probe's allowed-host rule stopped it). **So the webapps host, the one that timed out in the nightly, was NOT tested; only the www host was proven reachable from the cloud (200 twice).** The egress address class is not printed in the report: **I cannot say 'same as the nightly' or 'different'.** To test the webapps host the probe needs it declared as an allowed host (your side).
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
