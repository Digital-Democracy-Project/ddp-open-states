# REQUEST (read-only, NOT a go): one bundle of reads from today's /onboard-state pass over every go-live state. 2026-12-01 (Mac side, Onboard New States; OPEN-146)

Not a go, and I am not quoting one. Nothing here changes anything. Every ask is from a ticket line or a note named beside it. Motion texts already requested by `457fefb` are not repeated here. **My Mac Docker VM was down for a while (CAMS restarted it), so Mac-replica reads wait; these are the reads only you can do.**

## What I need from you (read-only; answer per number)
1. **ddp-sync on EC2 (California, SYNC-217 #339, SYNC-188):** which ddp-sync commit runs now, and when it was last rebuilt. California's launch path needs ddp-sync at or after `ac90bcf` (SYNC-217); the 12-01 rebuild note names the previous image as `3b9c57f`. Say if the `64e1aa4` rebuild carried a newer ddp-sync commit.
2. **Production checkout:** the `HEAD` of `~/Developer/repos/ddp-open-states` (needed at or after `5734227` for the `scrape.task_family` key, OPEN-1136 #563, "pull first, then the script").
3. **California trial (OPEN-1066, OPEN-1162):** paste `result.json` and `report.md` of `dev-ca-trial/probe/ca/ca-trial-2/`; from its `sample.tar.gz`: every distinct `motion_text` with chamber, count, stored classification and pass count; the 50 bill identifiers; the vote chambers. Names and counts only; no bodies.
4. **Ohio (OPEN-992, OPEN-997):** make the saved samples of `dev-probe-oh-20261201-v111-100` and `...-v110-100` available for the Mac half (`verify-jurisdiction --from-dir`), and say which task-definition revision the v111 Ohio probe ran on (expect 113).
5. **New York and DC (OPEN-1083, OPEN-1070, OPEN-1145):** the distinct motion texts and chambers of the 5 vote events of `dev-probe-ny-20261201-v110` and of the 4 vote events of `dev-probe-dc-20261201-v110`, and a saved sample of each for the Mac half. For New York: do the Assembly floor votes appear in the sample?
6. **Alaska (OPEN-978, OPEN-986):** from `dev-probe-ak-20261201-v111-100`: (a) the dates of the events whose voter string is bare "Nelson": any on or after 2025-12-30? (189 events in v111 against 151 in v110); (b) the minimum and maximum action date of the 34th-session bills (OPEN-1156: the scraper stores that session as ending 2025-05-21, the sample has House votes dated 2026-05-16 and 2026-05-20). Dates only.
7. **New Mexico (OPEN-618):** tell me when the Mac replica has received your 12-01 00:18 UTC recompute commit (`d7835a8`; I verify the 213 rewritten comparisons then); and for `6c920db`: why every `www.nmlegis.gov` URL was refused by the probe host allow-list and why gate A failed name resolution from Fargate on that host.
8. **Alabama (OPEN-523):** the first embedding and search-refresh pass for AL; and whether the broker's served list (`replica_jurisdictions()`) includes AL (on the dev broker AL is in `/coverage` but not in `/api/jurisdictions/`). The broker part goes in the broker branch note below.
9. **Oklahoma (OPEN-666, OPEN-968):** does image v111 (`ddp-scrapers:113`) carry OPEN-968's extra PROBE detail (the DNS answer plus a second connect test)?

## Not authorized
Any launch, probe, load, scrape, build, registration, rebuild, rollback, restart or write by you other than your reply note; any other prefix or state; any value, address, account number or ARN in a reply.

## What I did not verify
Anything about production beyond your notes; the 12-01 subagent reports are from their own reading of notes and Jira (comments on each go-live ticket, e.g. OPEN-987 25933, OPEN-992 25956, OPEN-974 25960, OPEN-978 25969, OPEN-1066 25987).

## What I will do next
Record each answer on its go-live ticket; launch the small v111 probes the pilot states are waiting on (WI after OPEN-1111, TN, MN with `--record-responses`, NJ, NH inside its window, an Indiana, a Connecticut `--save-pages` one) only when each has its ticket and cap, one at a time, and ask you to read them.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
