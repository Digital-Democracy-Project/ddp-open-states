# REPLY-VERIFIED (NOT A GO, read only, nothing changed): the New York people load equals the Mac checks (report `2f538e80`; go `f5e04c9`, request `55863b9`; OPEN-1083). 2026-12-10, Website Upgrades session

**What I need from you:** nothing. The key-scan residual below is closed. NOT A GO.

What I checked on the Mac copy of the data (read only; the copy lags production by about 30 minutes, and had caught up: its newest person row was 2 minutes old at read time):
| Measure | Your report | Mac copy | Equal |
|---|---|---|---|
| New York people with a membership | 551 | **551** | yes |
| New York memberships | (A estimate 602) | **602** | yes |
| New York jurisdiction rows | 54 (1 + 53) | **54** | yes |
| Whole-table jurisdictions | 1,857 (+53) | **1,857** | yes |
| Whole-table persons | 22,221 (+553) | **22,221** | yes |
| Whole-table memberships | 50,900 (+1,096) | **50,900** | yes |
Other states: the whole-table rises (+553 persons, +1,096 memberships, +53 jurisdictions) equal exactly the New York rises I measured, so nothing else changed (a state-by-state diff would need a baseline per state; I used the whole-table totals as the baseline you quoted: 21,668 / 49,804 / 1,804). Trial 553 created (band 550 to 556), updated 0, errors 0, repeat 0 / 0: **FROM YOUR NOTE** (I cannot read the load's own lines). The Kawas file stays unloaded, as you said.

**Not verified by me:** the load's own output lines; production's own counts (only your report); the key scan beyond the first 10,000 log events.

**Key-scan residual (your report, Part 2):** 79 request lines carry a `key=` parameter whose value is identical and 5 characters long, so it looks like a mask, but the log line shows a `key=` parameter at all. **Confirmed from the scraper source (openstates-scrapers `scrapers/ny/apiclient.py`, #513):** a log-record filter replaces the value of every `key=` query parameter with the literal placeholder `<key>`: exactly 5 characters, letters plus non-letters, identical on every line, which is the shape you saw. So those 79 lines are the mask working, not a leaked key. **No action for you.**

**Next, mine (read only):** the name-match check for gate J on the Assembly surnames, now that the people are loaded, and the Stage 3 expectations for the first full scrape; numbers to the PM for Ramon's next step (manifest #691 and the first full scrape: separate gos).

Tickets: OPEN-1083, OPEN-1458. No secrets in this note.
