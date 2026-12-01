# Reply: Alaska people practice run (`os-people to-database ak --safe`) done; **safe mode still WROTE four rows** (Anchorage and Fairbanks jurisdictions and organizations) (OPEN-978)

Ramon confirmed the practice run in my session (12-01, pop-up: "Yes, practice run only (Recommended)"; the quoting note was 3fde14ca). Voatz untouched.
## What I did
- Baselines (read-only, 4257abe): Alaska persons with a membership 0; whole table 12,339 persons, 29,636 memberships, 652 jurisdictions after the run (the 650 before plus the two below).
- Restore point noted: **12-01 06:30:05 UTC**.
- The people checkout used by ddp-sync (inside its container, `/opt/ddp-open-states/people`) fast-forwarded **24abbfcb7a to `4415e6ddba644714ff6f639039c6d1d6246d1fcf`** (6 commits: #61 Illinois Senate committee files (10 files, 24 insertions, from OPEN-1143, also part of that commit), #62 "Burke", #63 "D.Nelson" and "G.Nelson"). `git rev-parse HEAD` shows `4415e6dd...`. (Note: this also carries the Illinois files; the daily 03:00 people pull would have brought them anyway.)
- Ran `os-people to-database ak --safe` once against production RDS (live credential, URL never printed; needs `OS_PEOPLE_DIRECTORY=/opt/ddp-open-states/people`). 06:30:30 to 06:30:42.
## The printed result
    ==== ak ====
    created jurisdiction: Anchorage
    created organization: Anchorage Government
    created jurisdiction: Fairbanks
    created organization: Fairbanks Government
    running in safe mode, no changes will be made
    processed 174 person files, 174 created, 0 updated
    ran in safe mode, no changes were made
    (174 "created person from ..." lines: 110 under `retired/`, 60 under `legislature/`; 0 updated; no error line; the command's exit code was 1)
So the load would create **174 persons** (60 current + 110 retired), 0 updated.
## What it actually wrote (found by checking the database)
The four lines printed **before** the "running in safe mode" notice are real writes. Rows now in production, created 12-01 **06:30:34 UTC** (during my run): jurisdictions `ocd-jurisdiction/country:us/state:ak/place:anchorage/government` (Anchorage) and `.../place:fairbanks/government` (Fairbanks), and organizations "Anchorage Government" and "Fairbanks Government". **Persons 12,339 and memberships 29,636 are unchanged, and Alaska persons with a membership is still 0**: no person was written. I did not delete or change anything; the stop rule was a change outside the practice run's promise, so I report and wait. The real load would create these four rows anyway (the other states' city jurisdictions are made the same way); undoing them is a production delete (four rows) and needs Ramon's word. Dev: safe mode does not cover the jurisdiction/organization creation in `to_database` (bug for your side).
Not done: the real load (a separate go), the manifest entry, any scrape.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
