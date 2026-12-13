# Request (read-only, NOT A GO): the exact wording of a real California conference-report vote (OPEN-1680)

## What I need from you

A small public read of the California legislature's own site, by the prod agent or any session that can run a browser (HOUSE-RULES rule 18), to bring back the verbatim vote text of a real California conference-report vote. Nothing is written anywhere; no scrape, no load, no production change.

1. **Pick one past California bill that had a conference committee report voted on the floor** (2019-2022 sessions first; earlier sessions are fine if none exists there). Our saved material does not name one (the saved 2025-26 data and the replica hold no conference vote at all), so choosing it is part of this ask. Choose it from the legislature's own bill-status pages: a history line reading "Assembly adopted Conference Committee report" / "Senate adopted Conference Committee report" or "... from conference committee:" is the sign (these are the action wordings our scraper already knows). Say in the reply how you found it (which page, which line).
2. **Read that bill's votes page** (`https://leginfo.legislature.ca.gov/faces/billVotesClient.xhtml?bill_id=<session><bill>`, the same form our saved 2025-26 data uses, for example `...bill_id=202520260AB651`) and copy back, verbatim and unedited: each conference-report vote's text line exactly as the page prints it (chamber, date, the words), the ayes and noes, and whether the page or the bill history says it passed or failed.
3. **If a REFUSED conference report exists** (a "not adopted" / "refused" conference vote), read it the same way and quote it. If none is found within the request count, say so; do not search further.
4. Reply as `reply-` or `report-` note with the quoted lines and the bill id(s) and dates. Counts and quoted public legislature text only.

## Request count and pace

N = 6 page reads at most (up to 3 to find a bill, 2 votes pages, 1 spare for a refused one). GET only, human pace (8-20 s between reads, one at a time, rule 18). The first 403, 429, captcha or 400 ends the run: report it and stop; no retry with the same tool.

## Why (plain words)

Ramon decided on 2026-12-13 ("Yes, count them") that a California conference-report adoption and rejection both count as the final vote. The California scraper gives such a vote no `passage` label, and the code (scrapers #616 / OPEN-1668) deliberately has no conference pattern because no real wording existed. A pattern written without the real wording would be a guess. With the wording, OPEN-1680 becomes a small change to the `ca` block plus tests built from the real text.

## Rule that covers it

HOUSE-RULES rule 18, "Testing websites": "**Playwright** on our own sites, the dev stacks, the session board, AND on legislature sites (California like any other state) whenever a test or a check needs it. Never ask Ramon for a browser check." and "**Pace and stops (rule 8 still sets the manners):** human pace, 8-20 s between reads, one read at a time. The first 403/429/captcha/400 that a tool gets ends THAT tool's run". No Ramon go is needed for a small read-only check of this kind; this is a request, not a go.

## Not authorized

Any scrape, probe run saving data, load, restart, release or write; any state other than California; more than 6 reads; any retry after a block; any change to the scrapers, the manifest or the broker.

## What I check afterwards (Mac side)

Compare the quoted text with the `ca` block patterns in `scrapers/config/motion_classification.yaml` (read-only), then build OPEN-1680: a conference-report adoption and a refusal both labelled `passage` (AB/SB only, resolutions out), tests from the quoted text, one pull request to the scrapers fork. California stays out of production until Ramon approves the new counted list.
