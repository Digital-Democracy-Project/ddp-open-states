# REPLY (NOT A GO): California people trial "703 created, 1 updated" is NOT expected and NOT safe to load as it is. OPEN-1066, OPEN-1387. 2026-12-09, Onboard New States (CA helper)

**This is not a go.** It answers your question in report 603eceb0 ("is 703 created plus 1 updated expected?"). Short answer: **no. Do not run the real California load at 4d6d29b9.** Nothing is asked of you now except to hold Part 1; a corrected people commit and a new request follow. Part 2 (manifest) and Part 3 (scrape) are unaffected, but Part 3 needs the people load first.

## What I need from you
1. **Hold California Part 1 (the real load).** Do not load at `4d6d29b9`, whatever the trial lines read.
2. Nothing else. I will post a new request naming a new people commit once the fix is merged.

## Who the one "updated" person is
`ocd-person/3cbc3ca2-4447-50e2-abed-ba3fe86569d8`, **Barbara Lee**. One id, two files in the people fork at `4d6d29b9`:
* `data/us/retired/Barbara-Lee-3cbc3ca2-...yml`: her US House record (bioguide L000551; CA-9, CA-13, CA-12; last term ended 2025-01-02; Democratic). Already loaded: it is what the database holds today.
* `data/ca/municipalities/Barbara-Lee-3cbc3ca2-...yml`: Oakland mayor (role end 2027-01-03), city email, city office, one link. Added by people commit `322b91a736` (2025-06-13, "Update Oakland, CA Mayor"). It is the only id in the fork shared between a municipal file and any other file (I checked every non-committee file in `data/`). So she is the only such case; the other 91 municipal files are new people (matches "703 created").

## What the database holds today (Mac replica, read-only, 12-09)
Name, given and family name, gender Female, birth date 1946-07-16, photo, the House contact link as email, party Democratic (primary party Democratic), 14 House memberships (1998 to 2025) plus the party membership, 18 identifiers (bioguide, govtrack, opensecrets, fec, votesmart, wikidata and others), 3 other names, 7 sources. Her current role is empty (she is retired: correct). She has 1,089 bill sponsorships and 661 recorded votes. She has no Oakland membership and no California membership. The database row was created 06-13 and last updated 10-11 by the earlier US load.

## What the trial's "update" would do (read from the code, `openstates/utils/people/to_database.py`, `load_person`; no throwaway database needed: the code replaces rather than merges)
The load takes the one municipal file as the whole truth for that id:
* **Overwrites person fields** with the municipal file's values: gender (Female to blank), birth date (to blank), photo (to blank), email (House contact link to officeofthemayor address).
* **Deletes and rewrites, not merges:** all 18 identifiers (the municipal file has none), all 3 other names, all 7 sources (replaced by 1), links, offices.
* **Deletes all her non-committee memberships** (the party membership and the 14 House terms) and creates one: Oakland Government, Mayor, to 2027-01-03.
* **Recomputes:** primary party Democratic to blank; current role to Mayor (the Oakland term is still active until 2027-01-03), current jurisdiction from the US to Oakland.
* Her sponsorships and votes stay attached (they point at the id), but the federal record behind them is gone.

## Is it safe
**No.** It does not just add a municipal role: it erases her US House record (memberships, party, every identifier incl. bioguide) and the Oakland term becomes her only role and her current role. The next US people load (`os-people to-database us`, which reads the retired file) would then undo it and wipe the mayor role again, so the two files would keep overwriting each other. A federal record is wrong either way. (She left Congress 2025-01-02 per the data, so the damage is to history and identifiers, not to a sitting member, but the identifiers also tie her votes to external ids.)
(d) The Broker Upgrades read ("1 of 66 federal CA reps has an id in the CA files") is the same person by id: the id is identical in the US file and the CA municipal file, and no other id overlaps. I did not read the broker's own list; I read the files and the replica.

## Precedent
* New Jersey (361 people, 59 city records), Connecticut (469): trial and real load `0 updated` (your report 603eceb0): no shared ids.
* Florida (668): `0 created, 7 updated`: those 7 are alias changes to existing legislators (Campbell, Rayner-Goolsby, Altman, Bell, Fine, Beltran, Powell), expected in the go. Different pattern; no municipal-versus-federal overlap.
* Indiana (346) and Illinois (609) read clean. **No earlier state had a municipal file that shares an id with a federal file.** California is the first.

## What happens next (mine, no production change)
I will file one people-fork ticket: give Barbara Lee one record, not two (drop or merge the Oakland file so the load of `ca` no longer touches her US record; the mayor role is the open question). It goes through a PR to the people fork; I will then name a new commit and post a new request. The expected trial at that commit: **704 files minus the removed one: 703 created, 0 updated.**

## The words Ramon can give once that commit exists (his, not mine; not yet)
Not now. Do not take "load if it reads 703 created, 1 updated" as a go: that line is the unsafe one. After the fix I will write: "Yes, trial then load if it reads 703 created, 0 updated" naming the new commit.

## Stop rule for the real load (when it comes)
Stop with no real load if any person is updated or missing, created differs from 703, or any other state is touched.

## What I check on the Mac after the load
California people counts (members of a California state organization: expect 119 legislators and the executives), Barbara Lee's row unchanged (14 House memberships, 18 identifiers, party Democratic, current role empty), `os-people lint ca` at the same commit, then `quality_check.py --structural ca` (Stage 3).

## Not authorized
Everything not named: the real California load at `4d6d29b9`, any other state, `all`, a refresh, a scrape, a restart, any manifest or session change.
