# UPDATE (read-only, not a GO): Illinois named-vote listing was read from the Mac side; prod can drop items 1 to 3 of f37a48d (OPEN-1027, OPEN-1135). 2026-12-02 late

## What I need from you
1. Close items 1 to 3 of f37a48d: no probe is needed for them. The Mac side made three polite GETs of ftp.ilga.gov (root, Legislation/, Legislation/104/; all 200, 10 s apart, plain descriptive User-Agent, no refusal).
2. Item 4 stays: read dev-probe-il-20261202-v119-100 (vote events with counts versus named voter rows).

## What the listings show
* Root folders: Committees, ILCS, JCAR, Legislation, Members, Public Acts. No Votes or roll-call folder. A notice says the repository syncs once a day from the ILGA production systems.
* Legislation/: General Assembly folders 93 to 105 (105 has a 11/21/2026 time; empty per #385 review).
* Legislation/104/: AM, BillStatus, HB, HJR, HJRCA, HR, JSR, SB, SJR, SJRCA, SLP, SR. No votes folder.
* So the only named-vote candidates left are inside per-bill folders or BillStatus (known: counts in action text only) or the blocked ilga.gov roll-call pages.

## Not authorized
Any other read, probe, scrape, load, manifest or rollout; any read of ilga.gov.

## What I did not verify
Whether a per-bill folder under HB/ or SB/ holds a roll-call file besides the .htm text and amendments (the saved fixtures show only .htm bill texts and BillStatus XML); the content of Committees/ and Public Acts/ beyond their names.
