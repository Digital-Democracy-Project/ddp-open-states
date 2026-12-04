# REQUEST (read-only, NOT a go): New Jersey, one 100-bill probe on image v133 (revision 135), then read it: do roll calls appear, and which motion texts and stored labels? (OPEN-1029, OPEN-1175, BROKER-688, OPEN-1295; epic OPEN-146). 2026-12-04 (Mac side, Onboard New States)

Not a go, and I am not quoting one. This names the exact steps so the Project Manager can write a go. It is a small read-only probe of a public legislature site under Ramon's 2026-12-01 rule (at most 100 bills per run, dry run first, polite pace, stop at the first block). Nothing here writes to production, loads, scrapes into a database or changes the manifest.

## Why
* The v119 100-bill NJ probe (`dev-probe-nj-20261202-v119-100`) has been unread since 12-02 (asked in 'request-read-seven-small-probes-SC-NJ-DE-NY-IL-SD-KS-on-v119' and again in the 12-04 unread-probes request). If that read already exists, answer it in the reply file below and skip the new probe (item 3).
* v116 showed 0 vote events because the 10-bill limit ended before any bill with a roll call (2026 zips hold roll calls for 270 Assembly and 215 Senate bills). The probe is the only way to see real vote texts for the motion rules (OPEN-1175, merged) and the scorecard rules (BROKER-688, PR in progress). NJ has 0 bills on the Mac replica.
* v133 (scrapers 944a1c93, core ff3f5487) carries OPEN-1039 (#403), OPEN-1175 (#406), OPEN-1157 (#394) and core OPEN-1171 (#220). The 2027 vote zips (A2027, S2027) return 404 by design: a warning, not a failure.

## What I need from you
1. **Gates:** newest ACTIVE `ddp-scrapers` revision is 135 (v133); no NJ scrape, probe or ddp-sync job running; not Sunday 02:00 UTC or later that day, nor inside a nightly state's start window.
2. **Dry run first:** `probe-on-fargate nj --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-nj-20261204-v133-100 --out probe-nj-20261204-v133-100 --dry-run`. Report the printed command (revision 135, `--fargate`, 100 bills, no `--import`, prefix not `prod`).
3. **The probe itself holds until a go note names it:** New Jersey only; the flags above; that prefix; revision 135; launched once, no retry; stop at the first 403, 429 or challenge.
4. **Read the prefix (or the v119 prefix, if it exists) and write the read to this one file:** `notes/reply-nj-v133-probe-votes-OPEN-1029-20261204.md`. Say "not uploaded yet" if `result.json` is missing. It must carry: colour, wall clock, gates A to J with a one-line reason per non-PASS; bills reached; vote events; any traceback; the gate A session lines for 2025-2026 (as printed) and whether a 2027-2028 entry appears; a vote table, one row per distinct stored `motion_text` (numbers left in): `motion_text | chamber | stored classification | result | yes/no/other range | events`; named voter rows per event against the counts; and the distinct action texts on bills that have a roll call. Copy `report.md`, `result.json`, `sample.tar.gz` byte-exact to `notes/probe-samples-20261204/<prefix>/` with sha256 lines (not committing the tar if over 5 MB; say so).

## Not authorized
Any other state; any other prefix, size or retry; any scrape into a database, load, import, people load, archive, rollout or manifest change (the manifest has no `nj` yet; OPEN-1295 is a probing-only draft); `status: live`, `replica_routing`, a timing entry; anything on `prod`; a restart or rebuild; any full address, ARN or secret in the reply.

## What I check on the Mac side afterwards
Unpack the sample in its own empty folder, run `verify-jurisdiction nj --from-dir` (no `--import`), read the vote table against the merged motion block and the BROKER-688 rules, update OPEN-1029 (line 1 probe, line 3 votes exist, 3b rules), and tell the Project Manager.

Tickets: OPEN-1029, OPEN-1175, BROKER-688, OPEN-1295; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
