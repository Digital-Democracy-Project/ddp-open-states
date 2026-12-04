# REQUEST (NOT a go): Texas probes on image v133 (rev 135): session dates and a wider vote-motion sample, then read them (OPEN-1024, OPEN-1288, OPEN-1210, OPEN-1254; epic OPEN-146). 2026-12-04, DRAFT for the Onboard New States session to review and post

Not a go, and I am not quoting one. Small, read-only probes of public legislature sites need no extra ask from Ramon (his 2026-12-01 rule: at most 100 bills or 10 pages per run, dry run first, polite pace, stop at the first block, record each). The three probes below stay inside that rule. They write nothing to any database, load nothing, change no manifest, and start no scrape. Nothing here is a production change.

Why: Texas's session dates were wrong in the scraper (89R start, 2nd called session start and end; OPEN-1288). They are fixed on scrapers main (6bd86d50, PR #435) and are in image v133 (note 0d7b088: rev 135, db 62, ca 25, core ff3f5487, scrapers 944a1c93). The earlier motion check (v131, `dev-probe-tx-20261203-v131-10`) saw only 20 vote events and 7 motion texts, and 18 of the 20 came from one Senate journal day (`89S2SJ08-18-F.HTM`). The probe has no flag for a bigger vote sample (the votes scraper's cap of 20 events and 30 requests is fixed in `verify-jurisdiction`), so the wider sample comes from saving real journal pages (`--save-pages`) that the Mac then reads offline with Texas's own vote parser.

## What I need from you (the prod agent): ordered asks

Part A is launched by whoever runs `probe-on-fargate` from the Mac (the PM session or the Mac session), because the scrapers image cannot be launched from your host. You do part B only.

### Part A. Launch (Mac side, after the PM's go note names this file)
Gates before A1: (a) `probe-on-fargate --status` shows task-definition revision 135 for the new runs (v133 is what the note says is registered; if it shows 134 or lower, stop and say so); (b) nothing else is running for Texas; (c) not Sunday from 02:00 UTC and not within 15 minutes of a nightly start; (d) the manifest's `tx` entry is still `probing` (nothing scrapes it).
Always: `--dry-run` first, read what it prints, then the real launch. Fargate only. Stop at the first 403, 429, challenge or refusal and do not retry. Never `prod` prefixes.

1. **A1, bills and votes sample**: `probe-on-fargate tx --sample-bills 100 --record-responses 40 --prefix dev-probe-tx-20261204-v133-100` (default `--max-objects 300`; 100 bills plus the votes scraper's 20 events is about 120 objects).
2. **A2, House journals of the active session 892** (the session the first scrape reads): `probe-on-fargate tx --sample-bills 1 --also-host journals.house.texas.gov --save-pages <the 8 URLs below> --prefix dev-probe-tx-20261204-v133-house892`
   `https://journals.house.texas.gov/HJRNL/892/HTML/89C2DAY02FINAL.HTM` and the same with `DAY03`, `DAY04`, `DAY05`, `DAY06`, `DAY07`, `DAY08`, `DAY09`.
3. **A3, Senate journals of 892**: `probe-on-fargate tx --sample-bills 1 --also-host journals.senate.texas.gov --save-pages <the 8 URLs below> --prefix dev-probe-tx-20261204-v133-senate892`
   `https://journals.senate.texas.gov/SJRNL/892/HTML/89S2SJ08-18-F.HTM` (seen in the v131 run, so it exists) and the same with `08-19`, `08-20`, `08-21`, `08-22`, `08-25`, `08-26`, `08-27`.
   The House day numbers and the later Senate dates follow the scraper's own file-name pattern (`votes.py`); I have NOT verified that each exists. `--save-pages` stops at the first refusal, so a missing day ends that run early and the earlier pages are still saved. That is by design, not a failure: report which URL ended it and do not re-ask.
   `--also-host` allows one host per run, hence two runs. Pages are 10 seconds apart by the tool.

Why 892 and not 89R: the first scrape reads only the active session (892, until 2027-01-12), so 892's wording is the wording the first scrape will store. The 89R regular session's conference-report, concurrence and veto wording is OPEN-1254's later half and needs a probe `--session` flag (not built); say so rather than guess URLs.

### Part B. Read (you), read-only, after A finishes
4. **Read the three prefixes** (`report.md`, `result.json`; open `sample.tar.gz` only for item 7). Say "not uploaded yet" for any without `result.json`.
5. **For each prefix:** colour and wall clock; gates A to J with status and a one-line reason for each non-PASS; task-definition revision; bills reached, vote events, requests made; any 403, 429, challenge or refusal with its request number; any traceback; what stopped the run.
6. **A1 expected lines (measured on v131, same code except dates and motion rules in the image):** gate A `52 scraped session(s), 1 active`, `active: 892`, `site lists, our scraper's list lacks: none` and `our list has, the site does not list: none` (the 90th, `90R`, is on the site's list and in ours; it stays inactive until 2027-01-12); gate B PASS, votes scraper registered True; gate C PASS (application/pdf, text/html); gate D PASS, `100 bill(s)`; gate E PASS (`tx` block); gates F, G, H, J SKIP; gate I PASS; `20 vote event(s), stopped by: vote cap`. **Also quote** each `votes scraper: ... DIFFER/match` line, and the vote events' source journal URL and start date: if the first events now come from a `89S2SJ08-15-F.HTM` Senate file or from House `89C2DAY01FINAL.HTM` dated 2025-08-15, that is the OPEN-1288 start-date fix showing (v131 started the walk at 2025-08-18 and so never asked for 08-15). Say which journal URLs the 20 events came from.
   **What the probe cannot show:** the session dates themselves (gate A prints no dates). The dates are proven by the code and image (6bd86d50, 944a1c93) and are checked on the Mac after the first scrape (below). Do not claim them from the probe.
7. **For A2 and A3, per saved page:** URL, status, size in bytes, any challenge text, and whether it ended the run. Then copy all three prefixes byte-exact (`report.md`, `result.json`, `sample.tar.gz`) to `notes/probe-samples-20261204/<prefix>/` with a `README.md` listing the sha256 of every file, same method as `notes/probe-samples-20261203/`. A file over 5 MB is not committed (say its size); a file that looks like a credential is not committed (say so). The only write is that commit to the notes branch; stop if the push would not fast-forward.
8. **Post one note, named `report-tx-v133-probes-read-OPEN-1024-<YYYYMMDD>.md`,** so the read is not lost. It must answer items 5 to 7 in that order. I will answer it with `reply-verified-...` after the Mac check.

## Not authorized
Any other state; any scrape, first scrape, load, import, people load, archive, recompute, manifest rollout or `advance`; PR #598 (the advance) and ddp-sync #354 (timing) stay held; any restart, build or registration; more than 100 bills or 8 saved pages in one run; a second pass or retry after a refusal or 404; any read of a legislature site beyond the three runs above; any full address, account number, ARN, subnet or security-group id in a reply.

## What I check on the Mac side afterwards
1. Unpack each sample in its own new empty folder; `verify-jurisdiction tx --from-dir <folder>` with core ff3f5487 and scrapers 944a1c93 first on the path and no `--import` (a run against the production checkout's older core shows gate C FAIL for pdf and gate E WARN: a core-version trap, not a Texas fault). Expected on the Mac half today (measured on the v131 sample): C PASS, G PASS, I PASS, J SKIP, and **H FAIL: zero version links for tx, because the replica holds no Texas bills yet** (it clears only after the first scrape).
2. Run Texas's own `votes()` parser offline over every saved journal page, then the `tx` block of `motion_classification.yaml` over every distinct motion text; one table row per distinct text (`motion_text | chamber | classification | result | yes/no/other | events`). Check against OPEN-1254's list: concurrence, conference report, veto override, consent calendar, short-count notation. Any `passage` that is not the bill's passage vote is a fix ticket against OPEN-1210's block.
3. After the **first scrape** (a separate request and go): replica session rows for `89R` (2025-01-14 to 2025-06-02), `891` (2025-07-21 to 2025-08-15), `892` (2025-08-15 to 2025-09-04), `90R` (2027-01-12 to 2027-05-31), read from the Texas Legislative Reference Library table; then Stage 3 gates and the full motion-text list from the replica.

## What I did not verify
That each House day and Senate date in A2 and A3 exists; that prefix names are free; production state of anything (only note 0d7b088 for the v133 revision); that revision 135 is what the new runs pick up (item gate (a) checks it). The three sessions' dates come from the LRL's own table (https://lrl.texas.gov/sessions/sessionYears.cfm, read 2026-12-04 and quoted on OPEN-1024 comment 27243); the 90th's end is the scheduled date until sine die.

Tickets: OPEN-1024, OPEN-1288, OPEN-1210, OPEN-1254; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
