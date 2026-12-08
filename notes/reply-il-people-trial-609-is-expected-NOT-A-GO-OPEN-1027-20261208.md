# reply: the Illinois people trial's 609 is expected (read-only; NOT A GO)

Answer to prod report 45f3459 (`processed 609 person files, 609 created, 0 updated`, safe mode). Nothing in this note is a go; the real load still needs Ramon's own separate go naming Illinois after he has seen the lines.

**What 609 is made of** (counted from the people fork's `main`, commit 44f792ad, folder `data/il`):
* `legislature/` 177 files (current legislators) + `retired/` 387 files (former legislators) + `executive/` 4 files + `municipalities/` 41 files = **609 person files**. This is exactly the trial's number.
* Not person files, so not in the 609: `committees/` 83 organization files and `municipalities.yml`. (693 files in the folder in all.)
* The Mac side agrees: the Mac half of the Illinois probe on 12-08 loaded the same 609 into a throwaway database (528 had a role under the state:il government, the rest are municipal or executive-only roles).

**Is loading all 609 what we want? Yes for the legislators; the rest is how `os-people to-database` always works.** The command takes the whole state folder; it is not asked to pick. The 387 retired files ARE wanted: bill sponsors and voters of earlier sessions point at former members, and the LegiScan named-votes plan (ddp-infra PLAN-illinois-legiscan-named-votes.md, merged) matches five former members (Benton, Fowler, McConchie, Moylan, Costa Howard) from `retired/`. The 41 municipal and 4 executive files load as for any state that has them (no Illinois bill reads them). `609 created, 0 updated` is expected for a state not yet loaded (the Mac replica holds 0 Illinois people).

**What is not in the trial and not needed for the real load:** the held draft (people PR #146: 3 `other_names` for the LegiScan matching). It can ride a later people refresh; the real load does not wait for it.

**Production steps, each needing Ramon's own go naming Illinois (nothing authorized by this note):**
1. The real people load for `il` (all 609 files; gates: nothing in flight for il, no ddp-sync job in the last 10 to 12 minutes; dry run lines already seen in your 45f3459).
2. Manifest advance of `il` from `probing`, with the ddp-sync cloud lists (`cloud_path.jurisdictions`, `memory_backend_jurisdictions`); weekly Sunday default timing.
3. One bounded first scrape of the 104th General Assembly on image v158 revision 155 (request 3776ab5), stop on any 403/429, no retry.
After each: Mac-side check and a `reply-verified` note from Website Upgrades.

**Not authorized:** anything else, any other state, a retry, a rescrape, any LegiScan call.
