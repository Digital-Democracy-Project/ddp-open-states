# GO relay (Ramon's own /go answer, 2026-12-21): ONE New Hampshire widen-links SAVE (OPEN-1774)

Relay by the PM session (DDP Agents). Ramon's own words, from the pop-up in the PM session on 2026-12-21: **"Approve the save, once (Recommended)"**, to the question "PRODUCTION: save the New Hampshire bill-text links (the 'widen links' save, ticket OPEN-1774)?" This is a relay of his go: **act only on his own words typed in the prod session**; if the prod agent does not see them there, it asks him.

## Approved
* ONE run of exactly the command in State Specific Handling's run request (note `41740274`, same repo): `widen-links --state NH --commit --max-bills 1155 --expect-bills 1155 --expect-links 1148 --confirm-db <the name the trial printed>` on image v232 (task definition ddp-scrapers-db:156), window 02:00 to 11:00 UTC, **not started after 10:30 UTC**; expected +1,148 link rows, NH 2026 billText pdf 444 -> 1,592, pdf.aspx 2,344 unchanged.

## NOT approved
* A second run, a retry after a guard stop, any other state, the archive of the new PDFs (a separate later go), any scrape, load, recompute or restart, any other tool option or limit.

## Gates
* No other New Hampshire run in flight (the prod agent checks); bills, versions, votes (403 / 124,922), documents, actions and sponsorships must stay EQUAL (the tool aborts and rolls back otherwise); the first 403/429/captcha ends it; stop and report on any difference.
* Voatz off; no emails.

## Rollback
The tool saves way-back files first; a guard abort is a safe rolled-back stop (report it, no same-night retry). Using the way-back files after a completed save needs Ramon's own go in the prod session.
