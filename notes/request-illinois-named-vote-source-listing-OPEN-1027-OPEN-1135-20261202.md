# REQUEST (read-only, not a GO): Illinois, find a named-vote source on the legislature's file repository (OPEN-1027, OPEN-1135). 2026-12-02

## What I need from you
This note HOLDS: it asks for a read of a probe that does not exist yet. A person launches the one listing probe (Ramon's Mac command); I will post an update note naming its prefix. Until then only item 4 (the v119 read) applies.

1. After the parent launches ONE Illinois probe on the current image (v120) with `--also-host ftp.ilga.gov` and `--save-pages` for four listing pages only (the repository root, its Legislation/ folder, the Legislation/104/ folder, and the Votes/ or Roll-call folder if the root listing names one), read the saved files. Say "not uploaded yet" if not there.
2. For each saved listing: status, size, and the folder and file NAMES it shows (names only, no bodies). Tell me whether any folder looks like roll calls or votes (names, extensions, file times).
3. If a votes folder exists, read ONE saved vote file's structure only: do named voters appear (names plus yes/no), and does it carry the bill number and date. Counts of rows, no names of people beyond the first three last names.
4. Also read the v119 Illinois probe (dev-probe-il-20261202-v119-100), already requested on 12-02: vote events with counts only, per the earlier request.

## Why
Ramon 12-02: Illinois waits for named votes. The BillStatus XML carries counts in action text only (e.g. "Third Reading - Passed 048-004-000"). A named source may sit elsewhere on the repository.

## Gates / stop conditions
Stop at the first 403, 429 or challenge; one probe, 10 pages at most, polite pace, dry run first, `--record-responses`.

## Not authorized
Any other state, any rerun, any scrape or load, any manifest, release or rollout, any read of ilga.gov (only ftp.ilga.gov), any full address, ARN or key.

## What I did not verify
That the repository root has a votes folder at all (no root listing is saved); that any file there names voters.
