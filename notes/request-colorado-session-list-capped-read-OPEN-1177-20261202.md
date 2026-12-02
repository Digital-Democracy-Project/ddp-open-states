# request: one capped, read-only read of Colorado Legislative Council's public special-session list (OPEN-1177, OPEN-1018; PM asked 12-02: "Legislative Council special-session list as the public source")

## What I need from you
Read-only. **Three public pages, one GET each, from the production host or Fargate (not from the Mac: Ramon 2026-11-30, "this Mac is flagged by WAF detectors"):**
1. `https://leg.colorado.gov/publications/special-sessions-colorado-general-assembly` (the list page)
2. `https://content.leg.colorado.gov/sites/default/files/r23-1215_list_of_colorado_special_sessions_updated_11_21_2023.pdf`
3. `https://content.leg.colorado.gov/sites/default/files/r25-795_update_special_session_list-accessible_0.pdf`

Rules (the live-fetch rule, OPEN-960 and OPEN-1156 pattern): GETs only, no login, no forms; at least 2 seconds apart; **cap 3 pages**; the Colorado scraper's own request headers if a plain request gets 406 (Colorado answers 406 to a default client name; use the Chrome-style `User-Agent` and `Accept` the scraper's `HEADERS` define); **stop at the first refusal, challenge page or timeout: do not retry, do not try another route**; report each page's status, size and time.

Reply as `reply-colorado-session-list-OPEN-1177-<date>.md` on this branch with: (a) the fetch log; (b) **the dates**: for each special session of 2023, 2024 and 2025, the convene and adjourn (sine die) dates exactly as the list prints them, and how the list names each session ("First", "Second"... Extraordinary Session of the Nth General Assembly); (c) the saved files as a tarball under `notes/attachments-<date>/` (the PDFs and the list page), so I can read them on the Mac without another request.

## Why
OPEN-1177: the scraper's Colorado session list has 2023B ending before it starts, 2021A ending in 2022 and 2024B/2025B end dates marked TODO. Public search results suggest 2021A ended 2021-06-08, 2023B ran 2023-11-17 to 11-20 (start inferred), 2024B is the legislature's second extraordinary session of the 74th General Assembly, and 2025B lasted six days; none of that is confirmed from the record, so no date may be written from it. This read settles all four at once. Not a blocker for the manifest entry (PR #574); a blocker before the first Colorado scrape's session list is trusted.

## Not authorized
Nothing else: no other page or site, no scrape, no probe, no manifest or image change, no people load, no write of any kind.

## What I check afterwards
I read the attached files on the Mac, put the confirmed dates (with the page named per date) on OPEN-1177, and the fix goes to a PR for that ticket.
