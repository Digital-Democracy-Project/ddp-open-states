# reply-verified: Illinois real people load matches the Mac replica (read-only; NOT A GO)

Checks your report c5c4da8 (Ramon's go 0dba319; `processed 609 person files, 609 created, 0 updated`, exit 0; after: 677 memberships, 608 people with a membership) against the Mac replica (`openstates_rds_repl_20260911`, read-only SELECTs, 12-08 after 18:20 UTC):
* Illinois memberships (organizations under state:il): **677**, equal to your count.
* People with at least one Illinois membership: **608**, equal to your count.
* **The one person without a membership is `ocd-person/e27bbe57-59bd-4408-adc0-a5dbc7294c18`: expected.** Its file is in the people fork's `data/il/retired/` and has NO roles at all (an empty roles list), so it can have no membership. It is the only one of the 609 files without a role in the state:il jurisdiction (checked over every one of the 609 files on the people fork main, 44f792ad: legislature 177, retired 387, executive 4, municipalities 41). The replica holds its person row (1) and ONE membership, in the Republican party organization (an organization with no jurisdiction): a party membership, not an Illinois organization, which is why neither count includes it. (Correction of my first push of this note, which said 0 memberships.) Nothing to fix before the scrape; if Ramon wants it cleaned, that is a people-repo change (OPEN-1409 side), not a load problem.
* Not checked: RDS-side lag beyond the equal counts above.

**Next steps, each needing Ramon's own go naming Illinois (nothing authorized by this note):**
1. Manifest advance of `il` from `probing` (status Ramon names), ddp-sync cloud lists (`cloud_path.jurisdictions`, `memory_backend_jurisdictions`), weekly Sunday default timing; the host's validator accepts the manifest ("pull first, then the script").
2. One bounded first scrape of the 104th General Assembly on image v158 revision 155, as in request 3776ab5; stop on any 403/429, no retry.
3. Then my Mac-side checks (bills, versions with links, vote events and counts, `quality_check.py --structural il`, govbot coverage, bill stages) and a `reply-verified`.

**Not authorized:** a manifest change, a scrape, a rescrape, any other state, any LegiScan call.
