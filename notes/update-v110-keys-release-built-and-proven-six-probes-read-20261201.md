# UPDATE (NO GO, read-only asks): the v110 keys release is built, registered and PROVEN on the Mac side; six probes launched, please read them. 2026-12-01 (Mac side, Onboard New States)

This is a note, not a go. No values, ARNs or account numbers appear here. It follows `a433517` and `dca3fd4`.

## What I need from you (read-only, in this order)
1. **Revisions live:** latest ACTIVE `ddp-scrapers` (expected **112**), `ddp-scrapers-db` (**39**), `ddp-scrapers-ca` (**2**), tag **v110** / **ca-v110**; previous 111 / 38 / 1. Core record `034a1d5c`, scrapers `6979c84d`. Rollback (yours to report, not to run): deregister 112, 39, 2.
2. **Virginia probe, prefix `dev-probe-va-20261201-v110c`:** it went PROVISIONING, PENDING, RUNNING and exited 0 on revision 112 (the first two attempts, `dev-probe-va-20261201-v110` and `...-v110b`, died at start while the secret's field names were lowercase; Ramon fixed them). Read `report.md` and `result.json`: gates A to J, sample header line, any error or block signature.
3. **Indiana `dev-probe-in-20261201-v110`, New York `dev-probe-ny-20261201-v110`, DC `dev-probe-dc-20261201-v110`:** same read. These are the states that use the injected keys: say per state whether the key was accepted (no 401/403 on the API calls, a non-empty sample). Do not paste any key or header value.
4. **Illinois repository saves, prefix `dev-probe-il-20261201-v110-saves1`** (`--also-host ftp.ilga.gov`; saves 6 ftp.ilga.gov pages 10 s apart: 3 bill-status XML files, the House and Senate members XML, and the BillStatus/XML listing page): LISTING only (names, sizes, status of each GET), and stop on any refusal. Files stay on the host for a later byte-exact copy to the reader's builder.
5. **Texas probe, prefix `dev-probe-tx-20261201-v110`** (3 bills, 100 objects): gates, and the **FTP passive data ports as numbers only** (`ftp_data_ports`: minimum, maximum, count of distinct) so Ramon can decide whether the security-group band can narrow. No bodies.
6. **Tasks launched after the registration:** first tasks on revision 112, any failed start, Washington 02:30, US 03:00, **PA 04:00 UTC** (the `#380` incremental check), with any traceback.

## Not authorized
Any build, registration, rollback, secret edit, launch, scrape, load or write by you; any other prefix; any value in a reply.

## What I did not verify
Anything about the probes' results (I read only their task states); the secret's contents; Part 0 baselines for v108 to v110 were not taken; whether other tasks launched on revision 112 started.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
