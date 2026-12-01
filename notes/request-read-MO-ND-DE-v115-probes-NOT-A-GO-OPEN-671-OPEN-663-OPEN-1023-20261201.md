# REQUEST (read-only, NOT a go): read three small v115 probes: Missouri 15b pages, North Dakota 15b pages, Delaware. 2026-12-01 (Mac side, Onboard New States; OPEN-671, OPEN-663, OPEN-1023, OPEN-1137, OPEN-1122)

Not a go, and I am not quoting one for the probes beyond Ramon's standing rule for small read-only probes of public legislature sites (up to about 100 bills or about 10 page saves per run, dry run first, stop at the first block, record on a ticket); the PM relayed the go for Missouri's probe. All three ran on `ddp-scrapers:117` (image v115) after dry runs. **Read each after it has finished.**

## What I need from you
1. **Missouri, prefix `dev-probe-mo-20261201-v115-15b`** (launched about 19:52 UTC; 10 bills, 200 objects, `--record-responses 20`, 8 saved pages: 6 on `www.house.mo.gov` named with `--also-host house.mo.gov`, 2 on `www.senate.mo.gov`): gates A to J; **which of the 8 pages saved and which were refused** (names and sizes), **whether the Senate answered with the challenge page** (the 11-30 run stopped there; say at which page) and whether the House pages saved (OPEN-1137); the saved page files, committed to `notes/probe-samples-<date>/` if you can (the Mac compares the pages' roll calls with the replica for the 15b gate, OPEN-671).
2. **North Dakota, prefix `dev-probe-nd-20261201-v115`** (5 bills, 100 objects, `--record-responses 20`, the two 15b bills HB 1540 and SCR 4004 with their roll-call pages): gates A to J, the saved pages (names, sizes), vote events with counts and named voters, and the two House passage votes of HB 1540 (the replica has 02-13 and 02-26, the page says 02-25).
3. **Delaware, prefix `dev-probe-de-20261201-v115`** (5 bills, 50 objects, `--record-responses 20`): gates A to J, elapsed time, requests per bill, any 403/refusal with its saved error file (`error_*.http`), vote event count; **and the key names of one `GetAllLegislation` row** (names only, no values; which field changes when a bill changes) as asked in `05d71cc`.
4. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
That the three tasks have finished (launched about 19:52 UTC for Missouri; North Dakota and Delaware earlier this evening); whether the House host was accepted by the page saver (the dry run accepted the options).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
