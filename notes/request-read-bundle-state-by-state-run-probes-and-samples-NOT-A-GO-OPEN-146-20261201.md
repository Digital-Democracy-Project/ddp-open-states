# REQUEST (read-only, NOT a go): one bundle of reads after today's state-by-state run (addendum to `6e3c493`). 2026-12-01 (Mac side, Onboard New States; OPEN-146 and the state go-live tickets named below)

Not a go, and I am not quoting one. Every item is a read of something already on your host or in the bucket; nothing is launched, loaded, scraped or changed by you. Probes below ran under Ramon's standing small-probe rule (dry run first, polite pace, stop at the first block, `--record-responses`), launched from the Mac on `ddp-scrapers` revisions 115 and 116 (images v113 / v114).

## What I need from you (read-only)
**A. Probes launched today: read each after it has finished** (gates A to J with a one-line reason per non-PASS, the sample header line, warnings, error or block signatures, vote counts with named voters, distinct motion texts with chamber/count/stored classification/pass count where asked; saved responses by names and sizes):
1. **Hawaii `dev-probe-hi-15b-20261201-v113`** (OPEN-668): 10 bills; the 8 measure pages saved with `--save-pages` on host `www.capitol.hawaii.gov` (SB 3118, 3102, 558, 3187, 58; HB 2096, 1815, 2309): status, size, saved or not, any 301/403/429.
2. **West Virginia `dev-probe-wv-20261201-v113`** (OPEN-990): 10 bills, 200 objects, 3 saved documents: gate A (did the site answer from Fargate?), D, the listing of `_probe/wv/docs/` (.htm, .docx, .pdf), GET count, stop reason.
3. **Tennessee `dev-probe-tn-20261201-v113`** (OPEN-1026): 30 bills, 200 objects: gate D (was the IndexError at `scrapers/tn/bills.py` line 235 fixed?), the traceback if not, vote events and distinct motion texts.
4. **Vermont `dev-probe-vt-20261201-v113-100`** (OPEN-1068): 100 bills, 400 objects: gates, vote events, **every distinct motion text with count, classification, pass count**, and please upload its `sample.tar.gz` (the Mac half; gate E).
5. **Oklahoma `dev-probe-ok-20261201-v112`** (OPEN-666; request `e6ce7c5`, still open): the `PROBE` line (connect result and time; egress address left out) and gates.
6. **Illinois `dev-probe-il-20261201-v112-small`** (OPEN-1027; request `4216375`, still open): gates, whether the empty 105th folder is gone from gate A, vote events counts only.
7. **New Jersey `dev-probe-nj-20261201-v113`, Minnesota `dev-probe-mn-20261201-v113`**: already answered in `62eac95`. **For Minnesota (OPEN-1028) also:** the request log of that probe split into **list pages (`status_result.php` lists) versus bill pages**, with the request count and the elapsed seconds of each, so the per-bill rate can be separated from the one-time list walk.
8. **Connecticut listing `dev-probe-ct-20261201-v114-listing`** and **South Carolina `dev-probe-sc-20261201-v114-votes`**: already asked in `6e3c493`.

**B. Saved samples and files to attach on the notes branch (`notes/probe-samples-20261201/`) so the Mac half can run:** the `sample.tar.gz` of `dev-probe-ny-20261201-v110` (NY, OPEN-1083; item 5 of the earlier bundle), `dev-probe-dc-20261201-v112` (DC, OPEN-1070: 11 vote events, 10 bills; commit the sample and the distinct motion texts), `dev-probe-co-v106` (CO, OPEN-1018) and **its other 18 saved PDFs** (HB 1033, HB 1038, SB 080), `dev-probe-in-20261201-v111` (Indiana, OPEN-1085/1087): **the 20 saved response files** and **all 45 distinct motion texts with pass/fail counts** (only 6 are in `1d32ec0`), and `dev-probe-ca-20261201-v112` (California, OPEN-1066) with the motion-text table asked in `a638a18`.

**C. One-line reads of the host:**
9. **Delaware (OPEN-1023):** the key **names (not values)** of one `Data` row of `response_003` of `dev-probe-de-20261130-v108` (looking for a status, last-action or modified date field).
10. **The live scrapers image's commit**: which scrapers commit the running `ddp-scrapers` revision carries (revisions 115 and 116: v113 `bfc80296...`, v114 `218621a6...`), to settle whether #384 (Delaware streaming), #401, #390 and #404 are live.
11. **The Colorado, Wisconsin and Arkansas follow-ups:** Colorado's official session list and dates from the legislature's own pages, one capped read (OPEN-1177; at most about 10 pages, 5 s apart, stop at the first block); nothing for Wisconsin or Arkansas.

## Not authorized
Any launch, load, scrape, build, registration, rollback, restart or write by you other than your reply note; any other prefix or state; any security-group change; any value, address, account number or ARN in a reply.

## What I did not verify
That the probes have finished; the contents of any bucket folder.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
