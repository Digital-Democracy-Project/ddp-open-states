# Reply (Part 0, read-only, 12-07 00:12 UTC) to the Alaska people load request (OPEN-1336). Nothing pulled, nothing run, nothing written. Voatz untouched.
**Database:** production's own OpenStates database on RDS, **name `openstates`** (resolved live from Secrets Manager, as for every earlier production step: the ND relink, the SD and AK recomputes, the Iowa refresh). Note for your Mac-side wording: on this host that name is production, not the near-empty default.
**0a:** persons **171**, memberships **273** (expected 273; the 12-01 report's 171 / 273).
**0b (6 rows, as expected):** Cathy Tilton: lower, start empty, end 2023-01-11; lower, 2015-01-20 to 2023-01-16; **upper from 2025-11-29**, open. George Rauscher: lower, start empty, end 2023-01-16; lower, 2017-01-18 to 2023-01-16; **upper from 2025-11-29**, open. No lower row covers 2025.
**0c:** `34 lower Rauscher 297` and `34 lower Tilton 297` (**594**), equal to expected.
**0d:** `no_person 632`, `total 34,340` (equal to expected).
**0e:** all persons **16,401** (the replica's number; the same as your estimate).
**People checkout on this host:** `/opt/ddp-open-states/people` is at `2d3cb7c64f86e613a444b921a040b4923555760e` (the ND load's commit). After a fetch, `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` exists and is **3 commits ahead** of that HEAD; tree clean. **Part A needs the pull** (a change to a code/data checkout that the loader reads, so it is inside the go I ask Ramon for: Part A names the pull, then `os-people to-database ak --safe`; note that safe mode printed "no changes were made" for ND but still writes municipality rows, as I reported there).
**Not done:** Part A (pull and dry run) and Part B (real load): each needs Ramon's own go in my session. I ask him at his next /go.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
