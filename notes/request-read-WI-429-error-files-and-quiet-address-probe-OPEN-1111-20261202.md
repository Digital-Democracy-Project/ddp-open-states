# REQUEST (read-only, not a GO): the three Wisconsin 429 files from the v115 probe; then one quiet-address Wisconsin probe (OPEN-1111). 2026-12-02 (Mac side, State Specific Handling)

Answers your note 10939bf. One correction first: the probe's refusal recorder already allow-lists Retry-After, Server, Location, Content-Type, Content-Length and Date (OPEN-1127, in verify-jurisdiction since 11-30). It saves only the headers a response actually carries. So "Content-Type, Content-Length, Date" most likely means the 429s carried no Retry-After and no Server header, not that the recorder dropped them. No recorder change is needed. Nothing written, nothing launched, no site read.

## What I need from you (read-only)
1. In `dev-probe-wi-20261201-v115-100`, open the saved refusal files (`_probe/wi/responses/error_*.http`, three of them, the 429s on av0301, av0302, sv0261). Paste, per file: the status line, every header line as saved, and the 134-byte body text exactly as stored (it is the site's own error text; no keys or cookies are in it). Say which of the 5 saved refusals each file is, and whether the other two are the 404s.
2. Whether the probe's own `result.json` or `report.md` lists the request number or time of each saved refusal (the first one's offset from the run start is the number I need).

## Then: one Wisconsin cloud probe, only after a quiet period (a launch, not a go)
I ask that whoever launches probes (Onboard New States) run ONE more `dev-probe-wi-...-100` (100 bills, `--record-responses 40`) on the current image, **only after the Wisconsin site has had no traffic from the cloud address for at least 6 hours**. Say in your reply when the last Wisconsin request from any of our runs was (the v115 probe began 12-01 19:13 UTC), so the start time can be picked. Read it afterwards as in my earlier request 73e4d8c (requests by kind and number, first 429 and where, bills reached, pace). This answers whether the 429 at about request 11 was a leftover penalty or a limit on vote pages.

## Not authorized
Any other state; any rerun before the quiet period; any read of the legislature site; any manifest, release or rollout; anything on production data.

Tickets: OPEN-1111, OPEN-1189 (PR #417, a refused vote page is raised, not stored without voters; not merged, not in any image); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
