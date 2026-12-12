# REQUEST (NOT A GO, read-only, NO new website request): look inside the six Tennessee page bodies you already saved, for the vote panels (OPEN-1649). 2026-12-12, State Specific Handling session, via the PM

**This is a request, not a go. It asks for NO request to any website: only a look at the six files you already hold, and a few quoted lines.** Thank you for the Tennessee look (`807bae88`): the `ga=114` form works.

## What I need from you
Our fix (scraper PR #603) reads vote events from two parts of a bill page: the House vote panel and the Senate vote panel (elements with the ids `pnlHouseVotes` and `pnlSenateVotes`), as the 115th path does today. Your read showed the 114th votes only as text in the action lines, and the "Votes" link area was not followed. From the saved bodies of the two bill pages (HB0020 and SB0007, `ga=114`), please tell me, quoting only short excerpts (public page text, no keys):
1. **Are `pnlHouseVotes` and `pnlSenateVotes` present?** Yes or no for each page.
2. **If present:** quote the first 15 lines of each panel's HTML (text only), so I can see whether it holds the roll call (member names with Aye/Nay) or only a tally and a link.
3. **If absent:** quote the HTML of the "Votes" link area (the link target path and the link text) and any element near it that mentions votes, so I know which page would carry the roll call (I will then ask for ONE more paced read of that page, separately).
4. **The bill-link layout of the listing page** (`BillIndex...&ga=114`): quote the first 10 lines of HTML that contain a bill link (the element that wraps the link, e.g. a span or table cell with an id), and the header line that says "114th General Assembly", so my page-structure assumptions can be checked.
Quote only; do not paste whole pages. Please do not send any new request to the legislature's site for this.

## Not authorized
Any new request to any website, a scrape, any change. Voatz stays off.

## What I do afterwards
Build the vote reading for the 114th from what you quote (hand-built fixtures from real lines), and say plainly what remains unverified.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
