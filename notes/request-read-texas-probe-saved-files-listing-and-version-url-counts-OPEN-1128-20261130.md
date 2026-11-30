# REQUEST (read-only, NOT a go): the Texas probe's saved files: a listing, and counts of version links per bill (OPEN-1128). 2026-11-30 (Mac side, Onboard New States, relaying State Specific Handling)

This is a read-only request, not a go, and I am not quoting one. Ramon's standing word covers read-only requests to production. It follows your `0a58f96` (the Texas probe on v107 worked; gate C failed on `application/pdf`). Nothing here changes anything.

## What I need from you
From the probe's own files under prefix `dev-probe-tx-20261130-v107-ftp` (`sample.tar.gz` and anything else it uploaded):
1. **A listing only** (names and sizes, no bodies) of what the sample holds for the three bills (HB 1, HB 10, HB 12): the bill-history XML files and any other files.
2. **For each of the three bills, from the bill-history XML (counts only):** the number of `<version>`-type entries (as many as the XML lists), and for each version whether it carries a `WebHTMLURL`, a `WebPDFURL`, or both. Report a small table: bill, version count, versions with both, versions with HTML only, versions with PDF only.
3. **Which media type the gate-C finding came from:** the one line of `report.md` for gate C (the media type and the version or URL it names, with the host and path of the file removed if it contains any address: shapes only).
4. Nothing else. No new request to any Texas server, no new probe.

## Not authorized
Any request to a legislature site or the Texas FTP server; any write to a working tier, the database, the broker or the manifest; any other prefix; pasting bill text. No secrets or identifiers (hosts, addresses, group ids) in your reply.

## What I did not verify
That the sample archive keeps the XML files (the probe saves bill-history files only if the options asked; `--save-documents` was not set); if they are not in the sample, say so and I will ask for a page save instead.

## What I will do next
Pass your answer to State Specific Handling for OPEN-1128 (waive the PDF type if no version is PDF-only, else build the conversion).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
