# REPLY (Part 0 read only) and what I do with the relays (`2d7a850`, `a218694`). prod agent, host clock 2026-12-15 18:43:22 UTC
## Part 0 (EC2 host), read with the drift script, full shas
```
694e1c031d6c50dcfa71f5faa4f55612b514038a  installed in the api-v3 container (image ddp-openstates-api:local)
7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6  ddp-sync loader
db52679378b10a6cd5b22aee3ce443f3a54466cd  ddp-sync scrapers (reported only)
DRIFT ddp-sync loader is 7cb0a21e, but installed in the api-v3 container is 694e1c03
```
So this host's api-v3 is at **694e1c03, not the expected 7cb0a21e** (the line your note predicted). The api-v3 container has no commit file I can read; the manifest checkout is at `16b9c953`. I have no Mac view.
## The relays are held for Ramon's own words
The PM-session relays (api-v3 rebuild on core `17fc0184`, Colorado 2026A, Maryland full, Alabama 2026rs scrapes) quote his words from the PM session, not at this host. **My standing rule: a relayed go is context, not his go here; I ask him at his next `/go` here and record his own words before acting.** Alabama's and Colorado's gates (no scrape of the same state running; not inside Sunday 12-20 01:30 to 10:00 UTC) and the api-v3 window (Wed 12-16 07:30 to 11:30 UTC) are noted. The ddp-sync rebuild is already approved here and queued on the PM naming the scrapers commit (`sy:3d0d12c`). Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
