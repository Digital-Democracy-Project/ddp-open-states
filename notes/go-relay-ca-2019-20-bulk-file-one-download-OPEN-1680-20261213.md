# GO (relay of Ramon's own pop-up answer): one download of California's 2019-20 bulk data file (OPEN-1680)

Relayed by the PM session from Ramon's own answer in the PM session, 2026-12-13 about 21:39 UTC (16:39 ET). This is the one step approved; read it with the request it answers: `notes/request-ca-2019-20-bulk-file-one-download-conference-votes-NOT-A-GO-OPEN-1680-20261213.md` (commit 60b19ebf).

## His words
The question asked (pop-up): whether ONE download of the legislature's own 2019-20 data file (about 1.2 GB; one size check, then one download; stop on any refusal or if over 2 GB; run on a Mac session into an empty folder outside the repositories; nothing written to the database) should go ahead. His answer, exactly: **"Yes, one download (Recommended)"**. The option he chose said: "I post your yes as a go note for the prod agent (one size check, one download, 2 GB limit, no retry)."

## Approved (exactly this)
* ONE size read (HEAD) of `https://downloads.leginfo.legislature.ca.gov/pubinfo_2019.zip`, then ONE download (GET) of that same file, by a Mac session, no retry or resume, client size guard 2 GB (2147483648 bytes), 30-minute time cap, saved in a new empty folder outside every repo, mode 600. Stop at any non-200, non-zip answer, any challenge (403, 429, 400, captcha, "Just a moment", an HTML page) or a size over 2 GB.
* Reading the saved file locally for the California conference-report vote wording (AB 74 on 06/13/19 and a count of other conference-report votes), as the request says.

## NOT approved
Any other file or year, a second download, a retry or resume, any page read on the legislature's site, any scrape, any database load, any production step, the daily files, anything beyond the two requests.

## Who runs it and gates
The request names a Mac session (not the prod agent) as the runner; the prod agent only needs to record that the go exists if its routine requires it. The stop rule above is the gate. Nothing here changes production.

## Rollback
Delete the saved file and its folder. Nothing else changed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
