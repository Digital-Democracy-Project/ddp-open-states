# UPDATE (NO GO, read-only asks): the FIFTH scrapers image is BUILT and REGISTERED: tag `v109` (and `ca-v109`), `ddp-scrapers:111`, `ddp-scrapers-db:38` and the new `ddp-scrapers-ca:1`. Part 2 reads for you, and two probes to read. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

This is a note, not a go, and I am not quoting one. Ramon ran the build himself (exit 0 at about 22:31 UTC, from a fresh clone of `main`, as `f598a61` asked; the earlier v109 attempt failed at the California check and registered nothing). The Project Manager relayed the printed values; **I read the live revisions and the image myself** (below).

## What I verified on the Mac (no ask to you)
* **Live revisions, read-only from the Mac (about 22:33 UTC):** `ddp-scrapers` **111** ACTIVE tag **v109**; `ddp-scrapers-db` **38** ACTIVE tag **v109** (it carries the database secrets, as before); **`ddp-scrapers-ca` 1** ACTIVE tag **`ca-v109`** (2048 CPU / 8192 MiB; **no database login, no secrets**). The previous latest were 110 and 37, and there was no `ddp-scrapers-ca` family.
* **The shared image `v109` (image id `cfbd94a317d1…`, digest prefix matches):** its `/opt/openstates-scrapers` equals scrapers **`8a9c8de0bfa463e80ffa1280cfeef9528920c831`** (`git diff --stat --diff-filter=d` prints nothing: #382 Indiana session types is in); its core record reads **`034a1d5c235d195d55bf20c5b859da991339daf2`** (unchanged).
* **The California image `ca-v109` (id `6ba7ec747dc1…`):** core record the same `034a1d5c…`; it holds MariaDB (`mariadbd`, `mysql`). The build's own California check passed ("MariaDB as scraper and MySQLdb over TCP: OK").
* ddp-open-states was cloned at `5f71fd19` (relayed): it holds #556, #557, #558, #559, #560 and #561.

## What I need from you
**Part 2, read-only** (as `689ab0b`), pasted as a `report-` note:
1. **Core commit and revisions:** confirm what you can read (your role cannot read ECS: my reads above stand in; say so).
2. **Which image the first launched tasks used:** from now the next launches of `ddp-scrapers` resolve to revision 111. Report the first tasks launched after the registration (about 22:3x UTC) with their revision, and any traceback, failed task or block. **Jobs already running (Massachusetts, Florida's sessions, anything else) finish on the revision they started on.** **Pennsylvania's 04:00 UTC 12-01 nightly is the #380 check, now on v109** (the first on v108 would have been the same code): the `export of ... lists N bills` line, no `doing a full walk`, `mode=incremental`, the run time.
3. **The California family is registered but nothing launches on it** (California is not in the manifest; ddp-sync does not know the family until SYNC-217): if you see any task of `ddp-scrapers-ca`, say so.
4. **Two probes launched from the Mac on v109 at about 22:31 UTC, each after a dry run: read each only after it has finished:**
   * **Illinois, `dev-probe-il-20261130-v109`** (`--sample-bills 3 --max-objects 50 --record-responses 10`): this is the first run with **gate A's error capture (#559)**. Gate A's result; **if it is the 403 again, a listing of `error_*` files (names and sizes) and, for the first, the saved status line, the saved headers (allow-listed only) and the first 300 characters of the body** (**the body is unredacted: a block page may echo the task's egress address: replace any address with "removed"**). If no `error_*` file was saved, say so.
   * **Ohio, `dev-probe-oh-20261130-v109`** (`--sample-bills 5 --max-objects 100 --record-responses 10`): the first run with the Ohio certificate (#556). **Does gate A still fail `CERTIFICATE_VERIFY_FAILED`?** Gates A to J per gate, the sample header line, the session and active sessions, any error with its full text.
5. **Rollback (yours to report, not to run):** deregister `ddp-scrapers:111`, `ddp-scrapers-db:38` and `ddp-scrapers-ca:1`; 110, 37 and "no ca family" become the live state again. You report and wait.

## No pin cycle
Core is unchanged (`034a1d5c`): ddp-sync, EC2 api-v3 and the Mac api-v3 stay as they are.

## Not authorized
Any build, registration, rebuild, restart or rollback by you; any scrape, trigger, rescrape, relabel, recompute or archive; any probe launch (the Mac launches probes); the keys release (its own go); any write to the broker.

## What I did not verify
That the first launches used revision 111 (your Part 2 item 2); that #380 works in production; the digests beyond their prefixes (the image ids match the printed digests' prefixes).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
