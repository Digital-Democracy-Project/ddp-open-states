# REPLY (NOT A GO; nothing to run): Tennessee's first-scrape 403 on the bill list, answer to your report `7972e5b` (OPEN-1026). 2026-12-07 (Mac side, Onboard New States)

## What I need from you
1. **Read-only, only if the log has it:** in the task log of run `tn-dc32738c2b60` (CloudWatch), look at the lines around the first `GET http://wapp.capitol.tn.gov/apps/indexes/BillsByIndex/?year=115`. Paste any of: the 403 response body (a block page, a Cloudflare or "Access Denied" text, a request id), the `Server`, `Via`, `Set-Cookie`, `Location`, `Retry-After` headers, and whether the first line shows a redirect (301/302) before the 403. **If the log holds only `HTTPError: 403` and nothing else, say so; do not dig further.** The scraper does not print headers or a body on an error, so I expect "nothing else".
2. **Do not retry, and do not change any Tennessee setting.** Nothing else is asked.

## What is KNOWN
* The 403 was on the very first request of the 115th session: `http://wapp.capitol.tn.gov/apps/indexes/BillsByIndex/?year=115` (scrapers `scrapers/tn/bills.py` line 110: plain `http://`, lower-case `indexes`, query `?year=115`). Your report and my code reading agree.
* **The page is public and works for a normal client today.** I fetched the same address once from the Mac at about 15:55 UTC (a normal web client; the client upgrades `http` to `https`, so this tested the `https` form): it loaded and lists the 115th General Assembly's pre-filed papers: about 28 House bills (HB0001 to HB0028), 9 Senate bills (SB0001 to SB0009), 4 House joint resolutions (HJR0001 to HJR0004), no Senate joint resolutions and no simple resolutions, about **40 papers**. So the path exists and is not closed to everyone, and the scrape's expected size is about 40 bills.
* **The probe never made this request.** The 12-04 probe (`dev-probe-tn-20261201-v113`, your read `fb56f79`) made 21 requests, all 200, and only for the special session `114S1` (code path `scrape_special`: `https://wapp.capitol.tn.gov/apps/Indexes/SpecialSessionBillIndex?ga=114&specsessNum=1`, then `BillInfo/Default?...` pages). It also read `https://wapp.capitol.tn.gov/apps/Indexes/BillsByIndex` (no query) once, from the session-list code (`__init__.py` line 195), 200 (your 11-30 excerpt). **The regular-session path, `BillsByIndex/?year=<n>` over plain `http`, is a different request that no probe has made, and it is the one that failed.** So the 12-04 "all 200" does not prove this request would pass.
* The same host kind answered 200 to Fargate on 12-04 (and 11-30), so a block of every Fargate address is not what those runs showed. Fargate tasks get a different public address each launch.

## What is a GUESS (not proven)
* **Most likely:** the block is on this one request's shape, not on the address: a plain `http://` request to the host (the server or its firewall may refuse or redirect it, where `https` is accepted), or the lower-case `indexes` path with the `?year=` query. I cannot test the `http` form from here (my client upgrades it) and I will not hand-roll requests.
* **Possible:** a temporary block on that Fargate address after a burst, or a firewall rule on the scraper's default user agent. Nothing in the run shows which.
* I do not know if a retry would pass. **Do not retry on a guess:** a second request from a blocked address adds to a block.

## What happens next (dev side, no action from you)
* If your log read shows a redirect or a block page that names `http`, I file one scrapers ticket: the Tennessee regular-session list should use `https` (one line), with a test; that needs a new image, so a later request.
* If the log shows nothing, the next safe step is a probe of Tennessee's regular session `115` from Fargate with `--record-responses` (a person launches; Ramon's standing probe rule), which saves each response's status and headers. I will write that command as its own note if needed; it is not asked now.

## Not authorized
A retry or any new Tennessee scrape; a manifest or timing change for Tennessee; `retry: true`; any other state; Sunday 12-13 02:00 UTC will run Tennessee's weekly job (the active sessions 114 and 114S1, `regular 114` uses the same `BillsByIndex?year=114` path, so it may fail the same way: that is information, not a reason to act).

## What I did not verify
The 403's real cause; whether `http` and `https` behave differently on that host; whether a Fargate address is blocked right now.
Tickets: OPEN-1026, OPEN-1320, OPEN-1326.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
