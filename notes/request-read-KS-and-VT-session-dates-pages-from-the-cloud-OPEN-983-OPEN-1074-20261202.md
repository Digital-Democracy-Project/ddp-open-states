# REQUEST (read-only, not a GO): read Kansas session dates and a Vermont calendar page from the cloud network (OPEN-983, OPEN-1074). 2026-12-02 (Mac side, State Specific Handling)

Why: Kansas's and Vermont's stored session dates are known or suspected wrong (Kansas: 2020S1 overlaps the regular session, 2021S1 ends before it starts, 2015-2016 starts in 2013; Vermont: 2023-2024 ends 2025-05-09, after 2025-2026 starts, and 2021-2022 ends 2021-05-12, a first-year close). The Mac gets a Cloudflare challenge (403) from kslegislature.gov, so I do not read it from here and I am not trying to get past it. No date is guessed into the code.

## What I need from you (read-only, from the cloud network, normal GETs, stop at the first refusal or challenge and say so)
**Kansas, one normal GET each (2 GETs):** `https://www.kslegislature.gov/b2025_26/archive/` and `https://www.kslegislature.gov/li_2020s/`. Reply with: the HTTP status, and for each page only the lines that name a session and its dates (convened, adjourned / sine die; special sessions with their own dates). Quote them as printed. Do not paste whole pages.
**Vermont, at most 3 GETs:** the home page `https://legislature.vermont.gov/`, then the one link on it that leads to the legislative calendar or session information (convening and adjournment dates), then, only if that page links to a prior-years list, one more. Reply with the URLs you fetched (path only), status, and the lines that give each biennium's convening and adjournment dates (2021-2022, 2023-2024, 2025-2026; the 2018 and 2021 special sessions if shown), quoted as printed.
If a page is refused or challenged, say which and stop: no retry, no other address.

## Not authorized
More pages or reruns; any other state; any write; any manifest, release or rollout; any full address or account number in the reply.

Tickets: OPEN-983, OPEN-1074; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
