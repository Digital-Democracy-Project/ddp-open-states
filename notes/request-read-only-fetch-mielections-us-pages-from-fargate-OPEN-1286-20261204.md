# Request: read-only fetch of the Michigan Bureau of Elections results pages (OPEN-1286)

NOT A GO. This is a read-only request. Ramon's standing OK covers probes and page reads; nothing here is a scrape, a load or a change.

## What I need from you

1. From a Fargate task (or any host that can reach it; the Mac cannot: `mielections.us` times out from the Mac, in a browser too), fetch these pages with plain HTTP GETs and save the response text or files where I can read them. Please post a reply note with the output (status codes, content type, size, and the page text or file contents; for a large file, the file's first 200 lines plus a path or attachment I can read):
   * https://mielections.us/
   * https://mielections.us/election/results/
   * https://mielections.us/election/results/data/
2. From those pages, find and fetch the **2026 General Election (2026-11-03) certified results for State Senator (38 districts) and State Representative (110 districts)**: the certified results export or file(s) the Bureau publishes (a zip, txt, csv or xlsx per election, often under `/election/results/DATA/` or "Election Results Data Files"), plus the page that lists them. If a file is large, a short extract is enough: for each State Senate and State Representative district, the candidate names, party and total votes (or the file itself).
3. If a page needs a browser to render (JavaScript), say so and give the URL of the data call the page makes (its network request); do not run anything further.

## Why
OPEN-1286 (one-time turnover sweep): compare the people files' seated members with the official 2026 winners per state. Michigan's new term starts 2027-01-01. The people files already show one holder per seat; I need the official winners to find the differences. No other source is reachable (michigan.gov returns 403 to plain fetches; the Mac cannot reach mielections.us).

## Not authorized
Any scrape beyond the pages above, any people load or refresh, any database or production change, any other state, any restart, any deploy.

## What I check on the Mac side afterwards
I compare the winners to `data/mi/legislature` in the people repo and open a draft PR (new members start 2027-01-01; it merges only after people PR #96). I will reply with a `reply-verified-...` note only if you ask for one.
