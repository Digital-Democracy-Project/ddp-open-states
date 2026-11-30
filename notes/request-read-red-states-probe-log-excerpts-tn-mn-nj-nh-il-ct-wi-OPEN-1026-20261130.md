# REQUEST (read-only, NOT a go): log excerpts for six RED states from the probe `dev-probe-red-20261129` (TN, MN, NJ, NH, IL, CT; WI optional). 2026-11-30 (Mac side, Onboard New States; OPEN-1026, 1028, 1029, 1030, 1027, 1031, 1025)

Read-only, no go needed. Your report `e1ca2c4` gave each state's gate lines; the fix tickets need what the probe log shows around the failure (none of the failures carries a traceback line in the report).

## What I need from you
For each state below, from that state's own probe folder under the prefix (the task log excerpt the report carries, or the CloudWatch log of that one probe task if you can read it; do not open anything else), paste **redacted** (no secrets, no hosts other than the legislature's own site, no keys):
* **TN (OPEN-1036):** the full traceback of the `IndexError` (file, line, the source line) and the last 5 requests (URL path, status, size) before it.
* **MN (OPEN-1038):** the last 10 request lines (URL path, status, size) and any `EmptyScrape` / warning line before `no objects returned`.
* **NJ (OPEN-1039):** all request lines (URL path, status, size) and any warning before `no objects returned` (it ran 6.7 s).
* **NH (OPEN-1040):** the last 8 request lines before `RemoteDisconnected` (URL path, status, size) and the one that was cut.
* **IL (OPEN-1037):** the FULL `SSLError` text of gate A (the certificate message), and the gate B USER_AGENT line.
* **CT (OPEN-1041):** every `ftp://` request line and its outcome (the 11-30 log, not only the 10-31 digest).
* **WI (OPEN-1035), optional:** the number of requests to docs.legis.wisconsin.gov and to the main site before the 429, and the time span (first and last request time).
Answer as a note. If a log is not readable, say so; do not retry anything.

## Not authorized
Anything that writes; any scrape or load; opening anything outside the probe prefix/log of these runs; any retry.

## What I did not verify
That the excerpts exist in the report files (if only the gate lines are kept, say so and I will ask for a probe with more logging).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
