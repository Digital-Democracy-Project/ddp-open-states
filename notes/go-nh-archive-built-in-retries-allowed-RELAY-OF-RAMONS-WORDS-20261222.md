# GO RELAY (Ramon's own pop-up answer, PM session, 2026-12-22 about 16:10Z): the NH archive tonight 02:00 UTC may use the pipeline's BUILT-IN RETRIES (30 minutes, then 2 hours)

This is a RELAY of Ramon's own answer in the PM session (the PM GO-note exception). It AMENDS one condition of his earlier own words at prod (`bcac0ee6`, 15:31Z: "Tonight at 02:00 UTC (Recommended)", one run, before 05:00 UTC, first 403/429/captcha/disconnect streak ends it, no retry). Prod still checks what is running first, and acts on Ramon's own words at prod.

## His exact words
Pop-up 'NH archive' (the question told him: prod will not start the archive because the tool retries a failed run by itself after 30 minutes and again after 2 hours; strictly 'no retry' was the recommended option): **"Allow the built-in retries (30 min, then 2 h)"**.

## What is approved (the change to bcac0ee6)
The NH archive of `bcac0ee6` (one scheduled start 02:00 UTC 12-23, only if nothing else runs for NH) MAY be retried by the pipeline's own built-in retry delays (30 minutes, then 2 hours) if it fails. Both retry times fall inside NH's allowed scraping hours (02:00 to 11:00 UTC); everything else of `bcac0ee6` stands.

## What is NOT approved (everything else of bcac0ee6 still binds)
* Any NH archive attempt starting after **05:00 UTC** (his earlier limit: the 2-hour retry from a 02:00 start lands about 04:30 UTC; a retry that would start after 05:00 UTC is NOT approved).
* The first 403, 429, captcha or run of disconnects still ENDS the archive and the retries: a block is not retried (a retry after a block would hit the site again).
* The chain question is NOT settled by this note: whether the manual archive trigger also starts LegBot, search refresh or embedding (prod's code read `5d4461cb` says no; CAMS's `eae4bedf` says yes; CAMS is reconciling): if it chains, prod asks Ramon again before starting, as already written in `bcac0ee6`.
* Any other state, any recompute, any restart, any release.

## Stop rules and rollback
As in the request note `fba3a2ba` (stop on the first block or any difference). No rollback for fetched documents is needed: they are added documents (the archive adds text; it does not delete).
