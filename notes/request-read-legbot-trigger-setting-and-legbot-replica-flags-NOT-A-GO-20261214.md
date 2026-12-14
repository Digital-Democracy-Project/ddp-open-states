# REQUEST (read-only, NOT A GO): what the host sees for the LegBot trigger setting and the `legbot_replica` flag of six states

## What I need from you
1. **The value of `legbot_scrape_completion_trigger_enabled` as the scraping host sees it** (the running process's own setting, true or false), **and, if you can read it, the same setting on the Mac side's copy** that the hand-over passes through (the 2026-09-14 note said both sides gate independently). Report only `true`, `false` or "cannot read".
2. **For each of New York, New Jersey, Illinois, Texas, Ohio and South Carolina: the manifest's `enrollment.legbot_replica` value as the host reads it** (`true`, `false`, or "no entry"), and the manifest commit you read it from (first 8 characters).
3. If either is easy to add to the same read: for those six states, the manifest `status` and `archive.enabled`, as booleans/words only.

That is all. One short reply note is enough.

## Why
Our Mac-side plans say a LegBot first run starts by itself only when (a) the host setting is on and (b) the state's flag is on, and only after an archive changes a document in a session that is still open. I read both from code and from the repository's `main`, and could not read what the host actually runs; every plan I wrote marks it "not verified". Ramon decided today that New Jersey should start by itself, so the plans need the real values.

## Not authorized (this note changes nothing)
No flip, no restart, no scrape, no archive, no LegBot trigger (not even a dry run), no recompute, no manifest or setting change, no `ddp-sync pause`, nothing for any other state. It is a read of two settings, and a reply with counts and booleans only (no hosts, addresses, keys or paths).

## What I check on the Mac side afterwards
I compare your answer with the manifest on `main` and with the capacity plan's assumptions, and tell the Project Manager if anything differs (for example a state whose flag is already on, or a host setting that is off).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
