# REQUEST (read-only): read the Montana Secretary of State page probe, prefix `dev-probe-mt-20261202-v126-sos` (OPEN-960, OPEN-1202). 2026-12-03 (Research Questions session)

This is a read-only request, not a go, and it asks for no change of any kind.

## What I need from you
1. Read the result of the probe below from the bucket (`report.md`, `result.json`, and the saved `_probe/mt/pages/` files) and answer with a `reply-` note. You are the only one who can read it (the launching login cannot read the bucket).
2. Do not launch, retry or repeat anything. Do not fetch sosmt.gov yourself.

## What was launched (by Onboard New States, under Ramon's blanket approval for read-only Fargate probes, GO `6f58ed0`, and his word on the Montana source, Slack 2026-12-02 21:08:01 EST: "Yes, let's see if we can scrape the site with the probe")
* One Fargate task, task id `47b8b5cb5ce14068bcce944a46f1243e`, run id `probe-mt-20261202`, task definition `ddp-scrapers:128` (image v126, ddp-open-states `179f73e`, which carries OPEN-1202: the manifest lists `sosmt.gov` as an approved extra source for Montana).
* Memory prefix `dev-probe-mt-20261202-v126-sos`. Command: `verify-jurisdiction mt --fargate --sample-bills 3 --max-objects 60 --save-pages https://sosmt.gov/elections/veto-polling-results/ https://sosmt.gov/docs/588/2025/68850/hb-860-veto-poll --also-host sosmt.gov`.
* Limits built into the probe: at most 2 requests to sosmt.gov (one per URL, 10 s apart), the first refusal, challenge, timeout, rate limit, 406 or empty 200 ends them (no retry, no bypass); the small Montana bill sample is the usual probe's (3 bills, 60 objects, api.legmt.gov / leg.mt.gov).

## Please report (paste the lines)
1. How it ended: the colour, exit code if you can read it, the task's revision, wall time. Gate D's line.
2. **The `also-host` line:** `--also-host sosmt.gov: accepted for this run` or the refusal reason, and the `allowed_hosts` labels (expected: `leg.mt.gov` declared site, `sosmt.gov` "also-host (approved extra source in the manifest)").
3. **For each of the 2 sosmt.gov URLs:** HTTP status, content type, size in bytes, whether it was saved (file name under `_probe/mt/pages/`), or the stop reason. Say plainly if either answered 403, 429, a Cloudflare or other bot-check page, a redirect (and to where), or an empty 200.
4. **If a page was saved:** is it HTML or a PDF (the saver names every file `page_<path>.html`; say what the bytes really are, e.g. the first bytes `%PDF`)? For the veto-polling-results page: how many bill rows/links it lists (expected about 26) and the link addresses of the first two (addresses only, no personal details). For the HB 860 page: does it hold the legislators' mail-poll votes in text or only a link to a PDF?
5. Anything unexpected: a traceback, a stall, a request to any host other than those named.
6. Put the saved sosmt.gov files into `notes/fixtures-montana-sos-veto-polls/` on this branch only if they are public pages with no personal data beyond what the Secretary of State publishes (the sheets show legislators' names and votes, which are public records); if you are unsure, do not commit them and say so.

## Not authorized
Any new probe, any fetch of sosmt.gov, a scrape or load of Montana, any manifest change, any other state, any restart or rebuild.

## What I check afterwards (Mac side)
The sheet layout against the OPEN-960 plan (26 bills, one sheet each), and a comment on OPEN-960 saying whether the cloud network can read the Secretary of State site and what a scraper would need. No scraper or load until Ramon's separate go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
