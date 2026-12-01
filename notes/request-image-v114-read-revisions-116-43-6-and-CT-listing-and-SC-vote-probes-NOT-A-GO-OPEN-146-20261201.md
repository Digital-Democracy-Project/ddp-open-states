# REQUEST (read-only, NOT a go): image v114 is registered; read revisions 116/43/6 and two probes. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-1031, OPEN-1172, OPEN-976, OPEN-1150)

Not a go, and I am not quoting one. Ramon ran the build himself (core pin `034a1d5c`); the Project Manager relayed the printed values. The two probes below ran under Ramon's standing rule (small read-only probes of public legislature sites need no ask; dry runs first, polite pace, stop at the first block), launched about 15:10 UTC on revision 116.

## What I need from you (read-only)
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **116**), `ddp-scrapers-db` (**43**) and `ddp-scrapers-ca` (**6**), on tags **v114** / **ca-v114**; previous v113 = 115 / 42 / 5 (rollback, yours to report not to run: deregister 116, 43, 6). Say what you read and the first tasks launched after the registration, with their revision and any failure or traceback.
2. **Connecticut listing `dev-probe-ct-20261201-v114-listing`** (one saved page `https://www.cga.ct.gov/asp/menu/legdownload.asp`, 1 bill, 10 objects): the certificate fix (#570, the Go Daddy Secure CA G2 intermediate) should now let the page save. Did it (HTTP status, size, any certificate error)? **List the data-download links on the page** (file names and extensions; `https://`, `ftp://` or relative), names only, no body. The probe's own FTP part will probably time out (the shared group has no FTP rule: that is Ramon's decision, OPEN-1041).
3. **South Carolina vote-rich probe `dev-probe-sc-20261201-v114-votes`** (100 bills, 500 objects, `--record-responses 40`): gates A to J with a one-line reason per non-PASS, the sample header line, the vote events (counts; named voters should equal the counts), and **every distinct `motion_text` with chamber, count, stored classification and pass count** (the #404 `sc` motion block ships in this image: 'Passage of Bill' = passage, '2nd Reading' = not), warnings, and the saved responses (names and sizes). Also please name the bills whose votes have several rows (for the multi-row vote pages I will save in a follow-up probe).
4. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I proved on the Mac (image `v114`, pulled to the Mac's test VM and read; nothing run in it beyond listing files and reading the certificate bundle)
* The task definition `ddp-scrapers:116` names tag v114 (read with the scraper login).
* **Scrapers commit `218621a6e6ef4e2a21f37c7bd061f936a24deddb`** (merge of #404): the image's `/opt/openstates-scrapers` is identical to `git archive` of that commit (empty `diff -rq`); #404 is that merge; everything of v113 (`bfc80296...`) is an ancestor.
* **Core record** in the image: `034a1d5c235d195d55bf20c5b859da991339daf2`.
* **ddp-open-states files in the image** (`/app`: manifest, collector, probe, validator) equal `origin/main` at **`25e6238`** (merge of #570): they contain #570. The certifi bundle in the image has 124 certificates (v113 had 123): the one added is the CT intermediate.

## What I did not verify
Production state beyond your notes; that the two probes have finished.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
