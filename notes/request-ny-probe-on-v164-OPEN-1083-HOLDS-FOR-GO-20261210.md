# REQUEST (NOT A GO; HOLDS FOR RAMON'S OWN GO NAMING NEW YORK): ONE small New York probe on image v164 (`ddp-scrapers:161`) before the first full scrape (OPEN-1083, OPEN-1458, OPEN-1439, OPEN-1482). 2026-12-10 (Mac side, Website Upgrades session)

**Not a go and I quote none.** Ramon's recommendation, kept on 12-10 (/ask-me, relayed by the PM; see `update-ny-manifest-pr-691-and-stop-rule-OPEN-1482`): "One probe on v164 (ddp-scrapers:161) before the real run". It is launched and read by a **Mac session** (the PM session, which checks the Mac's AWS access first), **not by the prod agent**: your own notes `ffd771d` and `266fce5` say your host cannot launch or read probes, read ECS or the probe bucket, and Ramon's 12-07 decision (relayed in `248bdb2`) is "one probe per go that names the state". That is why this note is on ddp-open-states (where every probe note, the Indiana v158 one included, and the `probe-on-fargate` / `verify-jurisdiction` tools live) and not on ddp-sync (ddp-sync carries the scrape triggers; the probe is not a ddp-sync job). **The prod agent has nothing to run for this note.** Its only possible part is the optional read-only read at the end (Part 4), if Ramon wants it.

## What I need (from the PM session, on Ramon's go; the prod agent only if Part 4 is asked)
1. A go from Ramon in his own words naming **New York, this one probe, 100 bills, `--record-responses 20`, one run, no retry**.
2. The PM session runs the **dry run first** (prints the task command, launches nothing), checks the gates in Part 1, then launches once and reads the result (Part 3).
3. I (Website Upgrades) run the Mac half afterwards (Part 5) and post the read on OPEN-1083.

## Why (plain words)
No New York probe has run since the fixes: the last one (image v158, 12-08, prefix `dev-probe-ny-20261208-v158-100`) was **RED at gate A** ("get_session_list() returned no sessions", the Senate API had started refusing `full=true` with HTTP 400) and gate D's error was a consequence of it. Since then: scrapers #499 (the session-list error names the HTTP codes), **#513** (OPEN-1458: no `full=`, one fetch per bill, paced under the API's 10 requests a second and 4 in flight, a 429 waited out, the key scrubbed from every log line) and **#522** (OPEN-1439: the Assembly votes, scraped from `nyassembly.gov`, are no longer all hard-coded `passage`) all rode into **v164**. The first full scrape (about 8 to 11 hours, 15,000+ bills, one `nyassembly.gov` page per bill) would otherwise be the first live test of all three. A 100-bill probe costs minutes and about 100 Assembly page reads.

## The code and the image
* **Image v164 = `ddp-scrapers:161` / `-db:88` / `-ca:51`** (the PM's registered-image facts, `update-pm-v164-registered-image-facts`; scrapers `ce80e30b3e413bb260fefbfe1166f194d6b22ad9`, core `fcb67055972deb2b5c3d79d3a90373c826267dbc`). Reported by the PM; **I cannot read ECS** and did not verify it. Ancestry of the New York fixes in scrapers `ce80e30b` (checked by the Website Upgrades session, 12-10): #440 `586e8666`, #411 `dbe656d5`, #480 `35338f35`, #499 `aa83c18b`, #509 `527e52e2`, #513 `91cc78a4`, #522 `ce80e30b` are all ancestors.

## Part 1. Gates (all before the launch; any failure: do not launch)
1. Ramon's go naming New York (above), in his words, quoted in a `go-` note or the PM's launch record.
2. The **active** `ddp-scrapers` revision is **161 or newer** (read from ECS by the PM session) and carries `ce80e30b` (`git -C <scrapers checkout> merge-base --is-ancestor 91cc78a4 <its recorded scrapers commit>` and the same for `ce80e30b` succeed).
3. The `--dry-run` output names revision 161 or newer, `--fargate`, 100 bills, prefix `dev-probe-ny-20261210-v164-100` (never `prod`, no other state).
4. No New York run in flight (none can be: `ny` is `probing`, not scheduled); not within 10 minutes of Sunday 02:00 UTC or a nightly start (WA 02:30, USA 03:00, PA 04:00) or another probe of the PM's.
5. The task carries `NEW_YORK_API_KEY` (presence only, never a value): gate B of the probe itself reports it.

## Part 2. The command (the shape of the earlier probes; flags as used for the 12-04 100-bill probes and the Indiana v158 probe)
```
probe-on-fargate ny --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-ny-20261210-v164-100 --out probe-ny-20261210-v164-100 --dry-run     # first: print the task command, launch nothing
probe-on-fargate ny --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-ny-20261210-v164-100 --out probe-ny-20261210-v164-100                 # then once
```
* `--max-objects 400`: about 2 objects a bill (one Senate API response, one Assembly page); if the report says the cap was hit, that is a finding, not a retry.
* Pace: the scraper's shared limit is 60 requests a minute (about 2 s a bill), so 100 bills is about 3 to 4 minutes plus the session listing (one request per odd year 2007 to 2027). The only earlier pace on record is v110 (12-01): 3 bills, 5 Senate vote events in 5.3 s, startup included, pre-#513 code. Expect minutes, not hours; a probe still running after 20 minutes is a finding.

## Part 3. Stop rule and what the PM session reads
**STOP RULE (Ramon's, 12-10): the first HTTP 403 or 429 from `nyassembly.gov` or from the Senate API (`legislation.nysenate.gov`): stop, no retry, no second launch, report the host, the status and the log lines. Also stop on any 400, a traceback, or a key shown in a log.** **No key values anywhere:** #513 prints `<key>` in place of `key=<value>`; if any line shows a real `key=` value, stop, do not paste that line into a note, Jira or chat, and tell Ramon (the key would need re-registering). Never print, test or look up the key value; presence only.
**Expected result lines (my expectation from the code and the earlier probes, NOT measured on v164; a different line is a finding):**
| Gate | Expect | If not |
|---|---|---|
| A (sessions) | PASS: both `2025-2026` and `2027-2028` listed (#480; the 2027-2028 entry active from 2027-01-06) | FAIL with #499's text naming the HTTP codes: 401/403 key refused, 429 rate limit, 400 a parameter still rejected, 5xx server. Ramon's hand step (only on 401/403): confirm the key is active at nysenate.gov and is the one in the shared credentials (compare length and last 4 only) |
| B (key) | PASS, `NEW_YORK_API_KEY` present on the task (presence only) | report; do not search for the value |
| C (documents) | WARN or PASS (inconclusive in a bills-only sample; was WARN on v158) | note only |
| D (dry scrape) | PASS: 100 bills, vote events > 0 with `upper` AND `lower` both present, objects at or under 400, seconds, no traceback | no `lower` events: the Assembly page read did not return votes (#522 area): report the saved page names and sizes |
| E (motion rules) | PASS: the `ny` block labels "Floor Vote" `passage` and "<committee> Vote" not; and (#522) no Assembly committee-type roll call stored as `passage`. Read every distinct motion text with chamber, count, stored label, pass count | a new shape is a finding for OPEN-1145 / OPEN-1439, not a reason to launch again |
| I | PASS as on v110 | report |
| F, G, H, J | the Mac half (Part 5); H may warn about data age | |
Also read and record: the `PROBE` line and `scraper image: scrapers=<sha> core=<sha>` start-up line (quote it: expect scrapers `ce80e30b...`, core `fcb67055...`), the request log counts per host (Senate API vs `nyassembly.gov`), the chamber names printed for votes and bills, the 20 saved response files (names and sizes only), and the elapsed time.

## Part 4. Optional read-only read by the prod agent (only if Ramon asks; nothing else is asked of it)
The listing (names and sizes only, no contents of a key) of the probe's folder `dev-probe-ny-20261210-v164-100` and its `report` file, pasted into a `reply-` note. If it cannot read the probe storage (as in `ffd771d`), say so and stop; no other action.

## Part 5. Mac-side check afterwards (mine)
Unpack `sample.tar.gz` in its own empty directory, run `verify-jurisdiction ny --from-dir <that directory>` (the Mac half: gates F, G, H, J), read the vote table against the `ny` motion block, count the Assembly vote events and every distinct Assembly motion text, confirm none that is a committee or procedural roll call is `passage`, and record on OPEN-1083, OPEN-1458 and OPEN-1439. Only then do I size the first full scrape request (`b3ad324`'s three open questions: nyassembly.gov pace and host, the 6-hour `timeout_s`, probe first) and BROKER-671's 20-bill sample.

## Not authorized
Any probe other than this one (any other state, prefix, bill count or `--record-responses` value; a second launch or a retry, even after a stop); a New York scrape of any kind (`trigger/openstates-scrape/ny`, `full=true`, a dry scrape into a database); a people load; the manifest rollout (#691 or any); a `timing.ny` entry; session rows; `replica_routing`, scorecard steps, LegBot, Voatz, switch-on; any image build, registration or rollback; any value, address, account number or ARN in a reply; a read of the key's value.

## PROPOSED pop-up wording for Ramon (PROPOSED, NOT a go; nothing here is a go until he answers in his own session)
"New York: run ONE small test read first (100 bills, about 5 minutes, nothing stored in the database) on the newest image, to see that the Senate site accepts our key again and that the Assembly votes come back, before the 8 to 11 hour full scrape? It stops at the first 403 or 429, never retries, and never shows the key. (Recommended: yes. The last test, on 12-08, failed because the Senate site changed; the fixes have never been tried.)"

## Not verified
That v164 is the active revision and carries the fixes (the PM's read, not mine; ancestry of the PRs is mine); that the key is on revision 161; how many Assembly pages the 100-bill sample covers and whether it includes bills with Assembly floor votes (the sample is chosen by the probe tool); the probe's real pace on the new code; whether `nyassembly.gov` answers a Fargate address (never measured beyond about 3 pages at v110).

Tickets: OPEN-1083 (go-live), OPEN-1458, OPEN-1439, OPEN-1416, OPEN-1482, OPEN-1145, BROKER-671; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
